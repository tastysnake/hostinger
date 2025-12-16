"""Drilling exercise to remember the peg words for numbers.
Accepts an integer, which selects the words in the ten following positions.
Typing a zero means drilling numbers 1-10. No argument means drill everything."""


import random
from sys import argv
import time

# correct answer in the position it's supposed to have
# 1-10
answers = ["tie", "noah", "ma", "rey", "ala", "ajo", "cow", "afa", "bee", "taza"]
# 11-20
answers += ["teta", "tuna", "tomb", "tire", "towel", "toga", "tick", "dove", "tub", "nose"]
# 21-30
answers += ["net", "nun", "anime", "inri", "nail", "anillo", "neck", "knife", "nube", "mouse"]
# 31-40
answers += ["mate", "moon", "mummy", "mar", "mule", "match", "moco", "movie", "mop", "rose"]

start = 0

if len(argv) > 1:
    if not argv[1].isdigit():
        print("Give a positive integer as argument.")
        exit()
    else:
        start = int(argv[1])
        # check if there are enough numbers
        # the user gives a position counting from 1, which is how len() works
        # so we simply sum 10 and compare
        if not (start + 10) <= len(answers):
            print("Number too big.")
            exit()

        # change the list to only have those words
        new_answers = []
        for i in range(start, start+10):
            new_answers.append(answers[i])

        answers = new_answers
        
else:
    pass

# list with the time taken for each answer
times = []

# list with the number of attempts and the number of correct attempts
attempts = [0, 0]

# temporary list, that is reset every time
# the script goes through all numbers
temp_answers = [x for x in range(len(answers))]




def rightornot(myanswer, rightanswer):
    """Takes str myanswer, rightanswer and prints whether it's correct or not."""
    if myanswer == rightanswer:
        print("Correct!")
        for i in 0, 1: attempts[i] += 1
    else:
        print("Nope.\nThe right answer was: %s" % rightanswer)
        attempts[0] += 1

def question(w_or_n, num):
    """Takes int w_or_n and num.
If w_or_n is 0, asks for the word for the number num+1.
Otherwise, asks for the number corresponding to the word in position num+1."""

    if w_or_n == 0:
    # ask the word
        # apparently not using parentheses num+1 is a concatenation
        # adding start in case the user started from a different number
        myanswer = input("What's the word for %d? " % (start+num+1))
        rightanswer = answers[num]

    else:
    # ask the number
        myanswer = input("What's the number for %s? " % answers[num])
        rightanswer = str(start+num+1)

    return (myanswer, rightanswer)


##########################
##########################
##########################

try:
    while True:
        # I give more weight to number -> word
        # than word -> number
        w_or_n = random.choice([0, 0, 0, 1])
        #num = random.randint(0, len(answers)-1)
        # pick one from list and pop it so it's no longer available
        num = random.choice(temp_answers)
        temp_answers.pop(temp_answers.index(num))

        # regenerate if empty
        if temp_answers == []:
            temp_answers = [x for x in range(len(answers))]

        # measure time before and after
        time0 = time.time()
        myanswer, rightanswer = question(w_or_n, num)
        total_time = time.time() - time0
        times.append(total_time)

        rightornot(myanswer, rightanswer)
        #print("Time taken: %.1f s" % total_time)

        time.sleep(2)
        print("\n")

except KeyboardInterrupt:
    print("\nDone.")

# if no drills were made, no times were collected,
# and averages give a ZeroDivisionError
try:
    average = 0
    for length in times:
        average += length
    average /= len(times)

    print("Your average answer time was: %.1f s" % average)

    percentage = attempts[1] / attempts[0] * 100.0
    print("You guessed %.1f %% of answers correctly." % percentage)

except ZeroDivisionError:
    exit()
