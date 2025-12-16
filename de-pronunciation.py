# coding: utf-8

import urllib.parse, urllib.request, urllib.error, re
# to copy to clipboard, requires xclip
from os import system
from multiprocessing.dummy import Pool as ThreadPool

# multithread pool
pool = ThreadPool(10)
pattern = 'class="ipa".+?>(.+?)<'

def get_pron(word):
    # transform into URL-readable shit
    site = "https://de.wiktionary.org/wiki/%s" % urllib.parse.quote(word)

    # needs headers or it throws a 403
    try:
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/71.0.3578.98 Safari/537.36'}
        request = urllib.request.Request(site, headers=headers)
        contents = urllib.request.urlopen(request).read().decode("utf-8")
    except urllib.error.HTTPError as error:
        if error.code == 404:
            print("Word '%s' not found." % word)
            return True

        else:
            print("Connection problem. Aborting.")
            exit()

    results = re.findall(pattern,contents)

    if results == []:

        print("Word '%s' not found." % word)
        return True

    else:

        return results[0]

def main():
    try:
        while True:

            word_list = input("\nType word/phrase: ").split()

            pron = pool.map(get_pron, word_list)

            if True in pron:
                continue

            complete_pron = " ".join(pron)
            print("The pronunciation is: %s" % complete_pron)

    except KeyboardInterrupt:
        print("\nDone.")

if __name__ == "__main__":
    main()
