import random
import time

number = random.randint(1, 10)


def intro():
    print("May I ask your name? ")
    global name
    name = input()
    print(name + " We are going to play a game. I am thinking of a number between 1 and 100")
    if (number % 2 == 0):
        x = 'even'
    else:
        x = 'odd'
    print("\nThis is an {} number".format(x))
    time.sleep(.5)
    print("Go ahead guess! ")


def pick():
    guessTaken = 0

    while guessTaken < 6:
        time.sleep(.25)
        enter = input('Guess: ')

        try:
            guess = int(enter)
            if guess <= 100 and guess >= 1:
                guessTaken = guessTaken + 1

                if guessTaken < 6:
                    if guess < number:
                        print("The guess of the number that you entered is too low")
                    if guess > number:
                        print(
                            "The guess of the numver that you have entered is too high")
                        if guess != number:
                            time.sleep(.5)
                            print("Try again!")
                        if guess == number:
                            break

                    if guess > 100 or guess < 1:
                        print("Silly goose! That number isnt in the range ")
                        time.sleep(.25)
        except:
            print("I don't think that" + enter + "is a number Sorry")

        if guess == number:
            guessTaken = str(guessTaken)
            print("Good job, {}! You guessed my number in {} guesses!".format(
                name, guessTaken))

    if guess != number:
        print("Nope, The number I was thinking of was " + str(number))


playagain = "yes"

while playagain == 'yes' or playagain == 'y' or playagain == "Yes":
    intro()
    pick()
    print("Do you want to play again?")
    playagain = input()
