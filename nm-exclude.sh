#!/bin/bash
# exclude domains from VPN

# take a list of domains from $DOMAINS file and route them
# through the default interface.
#
# also updates the $RMSCRIPT to run after the VPN is down
#
# since this is a NetworkManager dispatcher, it'll get
# the interface and event as $1 and $2


#### CONSTANTS ####

DOMAINS="$(dirname $0)/nm-exclude_list"
DEV="wlp1s0"
VPNDEV="wg0"

DNS1=1.1.1.1
DNS2=1.0.0.1

RMSCRIPT="$0"-revert
RMCMD="$( sed 's/^ \+//' <<EOF
    #!/bin/bash
    if [ "\$1" != "$VPNDEV" ] || [ "\$2" != "down" ]; then exit; fi
    ip route del $DNS1
    ip route del $DNS2
EOF
)"

# exit if not the desired interface and event
# (was having trouble when switching WiFi, as VPN still was up)
#if [ "$1" != "$VPNDEV" ] || [ "$2" != "up" ]; then
if [ "$2" != "up" ]; then
    exit
fi
    

#### SYSTEM VALUES ####

ROUTES="$(ip route)"
PREFIX="$(
    ip a show dev $DEV |\
    # -o shows only the match, and there's IP and gateway
    grep -Eo '([[:digit:]]{1,3}\.){3}' |\
    head -n 1)"

GATEWAY="${PREFIX}1"
METRIC=$(echo "$ROUTES" | grep "$VPNDEV" | awk -F' ' '{print $NF}')


#### CHECKS ####

# exclusion file
if [ ! -f "$DOMAINS" ] || [ ! -s "$DOMAINS" ]; then
    exit
fi


#### MAIN SCRIPT ####

# add localhost
# ignore if found
grep "${PREFIX}0/24" <<< "$ROUTES" >/dev/null
if [ $? -ne 0 ]; then
    ip route add "${PREFIX}0/24" dev "$DEV"
    RMCMD="${RMCMD}\nip route del ${PREFIX}0/24"
fi



# get sites

SITEIP=""

# need to resolve IPs through default interface
ip route add $DNS1 via $GATEWAY metric $(( $METRIC - 1 ))
ip route add $DNS2 via $GATEWAY metric $(( $METRIC - 1 ))
resolvectl dns $DEV $DNS1 $DNS2

while read -r DOMAIN; do
    # need to use default interface due to CDNs and stuff,
    # also need to tell the interface these domains should be DNS resolved
    # from other resolver
    
    while read -r SITEIP; do
        ip route add $SITEIP via $GATEWAY metric $(( $METRIC - 1 ))
        resolvectl domain $DEV "~${DOMAIN}"
        RMCMD="${RMCMD}\nip route del $SITEIP"
    done < <(host -t A $DOMAIN 1.1.1.1 | grep address | cut -d' ' -f 4)
done < "$DOMAINS"


echo -e "$RMCMD" > "$RMSCRIPT"
chmod +x "$RMSCRIPT"
