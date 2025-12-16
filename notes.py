from random import shuffle
from sys import argv

two = False

# if argument, then only the sharps
notes = ["A", "A#", "B", "C", "C#", "D", "D#", "E", "F", "F#", "G", "G#"]

if len(argv) > 1:
    if argv[1] == "normal":
        notes = ["A", "B", "C", "D", "E", "F", "G"]
    elif argv[1] == "sharp":
        notes = ["A#", "C#", "D#", "F#", "G#"]
    else:
        two = True


try:
    if two == False:
        while True:
            shuffle(notes)
            for note in range(len(notes)):
                dummyvar = input("Play note %s" % notes[note])
    else:
        while True:
            note = 0

            shuffle(notes)
            while note < len(notes) / 2:
                dummyvar = input("""Play note %s ascending,
and note %s descending""" % (notes[note], notes[note+1]) )
                note += 2

except KeyboardInterrupt:
    exit()
