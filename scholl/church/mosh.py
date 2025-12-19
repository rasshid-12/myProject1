import random

numberToGuess = random.randint(1,100)
while True:
    try:
        guess = int(input("guess the number: "))
        if guess > numberToGuess:
            print("too high")
        elif guess < numberToGuess:
            print("too low")
        elif guess == numberToGuess:
            print("you guessed correctly")
            break
    except ValueError:
        print("invalid input")

