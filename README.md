# Linux repo

This is a collection of scripts I've written to automate a couple of things in my laptop.
I don't have documentation; most of this is for personal use and fairly unmaintained.

But here's a quick explanation of every file.



## clon.py

I have personal Google, MEGA and OneDrive accounts and wanted to sync content
from my personal computer into these accounts. I found [rclone](https://rclone.org/) worked pretty well,
so I made this wrapper in Python.

It's pretty simple, relies on reading from a CSV the list of destinations, file
exclusion patterns, and the series of local and remote folders to sync.

I also attached to this repo `clon-dests.csv`, `clon-exclude` and `clon-onedrive.csv`
as sample configuration files.


## nm-exclude.sh

My desktop has a commercial VPN which autoconnects using WireGuard, and I wanted
to exclude certain domains from loading through the tunnel (such as Gmail), to
avoid issues due to changed locations.

I chose using NetworkManager dispatchers and this is the script that runs upon
VPN connecting and disconnecting. It simply resolves a list of domains from
`nm-exclude_list` into their IPs using a set DNS resolver, then adds them to
the routing table with a lower metric than the VPN.

To fix domains not resolving properly when tunnel is active, I dynamically
set those using `resolvectl`.

This works because the VPN only adds new routes, not an entirely new table.


## hostinger-api.sh

This is an experiment to use [Hostinger's new
API](https://developers.hostinger.com/). I added an API to the account and
stored the secret under `~/.apitoken`, along other secrets I have.

The script is just a wrapper under `curl` to interact with the API for a couple
actions, like listing VPS, listing SSH keys, and adding or removing them. 


## bash_functions

Random functions for my login console:

- `tag` to tag MP3 files using `id3v2`
- `m3u8` to read all video files from an M3U8 index and get the final video file,
    using `ffmpeg`. It's useful when I want to watch a video offline but the source
    is only available as a stream in a website.
- `winshare` mounts my shared network Windows drive
- `mysyncconflicts` is related to [Syncthing](https://syncthing.net/), a file sync
    solution. When it detects that two nodes have updated a file simultaneously, it
    renames one of them as `file.conflict.extension`, and I wanted to automatically
    find them and store in a temp file.


## de-pronunciation.py and de-download.py

I was learning German and added these two scripts to make life easier.

- `de-pronunciation.py` takes a list of German words, searches phonetic
  spelling from
[Wiktionary](https://de.wiktionary.org/wiki/Wiktionary:Hauptseite) and outputs
it to the console
and Python's `urllib`
- `de-download.py` takes an URL from [this course](http://www.joycep.myweb.port.ac.uk)
    and downloads all WAV files, to then convert them to MP3 and store them in
    a folder. Requires `ffmpeg` for the conversion.

    You may try [this page](http://www.joycep.myweb.port.ac.uk/abinitio/chap1-1.html)
    to test, as not all pages have valid audio links.


## notes.py

Iterates randomly through the musical scale one at a time, with or without
alterations (sharp or flat), to help me practice with the guitar.


## peg-words.py

When I was learning how to memorize more efficiently, I experimented with the
[Peg system](https://en.wikipedia.org/wiki/Mnemonic_peg_system) for the numbers
1-100.

The script helps with the drill exercise for learning, taking an argument to indicate
which numbers I'm memorizing and timing my answers. It gives a short summary when
finished.


## wordpress/

Small (unfinished) Ansible project to install a couple WordPress sites on an Apache
webserver in a VM using AlmaLinux, with nginx as reverse proxy and PHP-FPM.
Planning to also add a second VM to monitor the first with Grafana dashboards.
