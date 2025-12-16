# coding: utf-8
"""Download all audio. Needs a .wav to .mp3 script
at the same level in the directory."""

import re, os, urllib.request, sys
from sys import argv
from multiprocessing.dummy import Pool as ThreadPool

pool = ThreadPool(10)
script = argv[0]
scriptdir = re.sub("^(.+)/\\w+\\.py$", "\\1", script)
baseurl = "http://www.joycep.myweb.port.ac.uk/pronounce/audio/"
currentdir = os.getcwd()

def download_wrapper(listparams):
    """A wrapper for the 'map' function, to
    be able to call the download function."""

    filename = listparams[0]
    url = listparams[1]
    count = listparams[2]

    return download(filename, url, count)

def download(filename, url, count):
    """Downloads 'filename' with 'url' URL.
    Returns True if it was a .wav, False otherwise."""

    regex = "^(.+)\\.(mp3|wav)$"
    ext_re = "\\2"

    ext = re.sub(regex, ext_re, filename)
    new_filename = str(count) + "." + ext

    with open(filename, 'wb') as track_file:
        try:
            track_file.write(urllib.request.urlopen(url).read())
        except IOError:
            print("Connection problems. Aborting...")
            exit()

    print("File %s downloaded." % new_filename)

    os.rename(filename, new_filename)

    if ext == "wav":
        return True
    else:
        return False

def convert_wav(there_is_a_wav, top_url, scriptdir):
    """If list 'there_is_a_wav' has a True value,
    then convert .wav's; else, don't."""

    if True not in there_is_a_wav:
        print("\nFinished downloading from %s." % top_url)
    else:
        print("\nFinished.")
        print("\nConverting .wav files.")
        files = "\n".join(os.listdir(os.getcwd()))
        wav_files = re.findall("(\\d+?\\.wav)\n*", files)

        for track in wav_files:
            wav_to_mp3(track)
        
        print("\nFinished downloading from %s.\n" % top_url)

def wav_to_mp3(filename):
    
    new_filename = re.sub("^(.+?)\\.wav$", "\\1.mp3", filename)
    os.system("ffmpeg -loglevel quiet -i '%s' -q:a 5 -map a '%s'" % (filename, new_filename))
    os.remove(filename)
    print("'%s' converted." % new_filename)

def find_matches(page):
    """Finds all audio *.mp3 or *.wav files
    within 'page' and returns a list with
    the results."""

    # list with (basename, extension) tuples
    matches = re.findall("/(\\S+?)\\.(mp3|wav)", page)
    single_matches = []
    for i in range(len(matches)):
        matches[i] = ".".join(matches[i])
        #matches[i] = matches[i][0] + "." + matches[i][1]

        if matches[i] not in single_matches:
            single_matches.append(matches[i])

    return single_matches

def check_dirname(dirname):
    """Checks if 'dirname' exists. If so,
    it asks the user to continue.

    A negative returns None. A positive
    returns an integer, the amount of mp3's
    in the folder.

    If it doesn't exist, then 'dirname' is
    created, and the function returns 0."""

    if dirname in os.listdir(os.curdir):
        print("\nDirectory already exists.")
        answer = input("Continue? (y/n): ")
        if answer == "y":
            os.chdir(dirname)
            file_list_line = os.popen("ls *.mp3|sort -n").read()
            file_list = file_list_line.split("\n")
            if len(file_list_line) != 0:
                # remove some whitespace in the end
                file_list.pop()
                biggest_file = file_list.pop()
                return int(re.sub("^(.+)\\.mp3$", "\\1", biggest_file))
        else:
            return None

    else:
        os.mkdir(dirname)
        os.chdir(dirname)
        return 0

def go():
    """Main function."""

    while True:

        top_url = input("\nType URL: ")
        dirname = input("\nType dirname: ")

        count = check_dirname(dirname)

        if count is None:
            continue

        try:
            page = urllib.request.urlopen(top_url).read().decode("utf-8")
        except IOError:
            print("Connection problem. Aborting...")
            exit()

        single_matches = find_matches(page)
        
        file_list = []
        for i in range(len(single_matches)):
            filename = single_matches[i]
            url = baseurl + filename
            file_list.append([filename, url, i + count + 1])

        try:
            there_is_a_wav = pool.map(download_wrapper, file_list)

        except IOError:
            print("Connection problem. Aborting...")

        convert_wav(there_is_a_wav, top_url, scriptdir)

        os.chdir(currentdir)

if __name__ == "__main__":
    try:
        go()

    except KeyboardInterrupt:
        print("\nFinished.")
