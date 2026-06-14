# Simple game helpers
import time
import random

def wait(seconds):
    time.sleep(seconds)

def roll_dice(sides=6):
    return random.randint(1, sides)

def simple_guess_game():
    secret = random.randint(1, 100)
    print('Guess a number between 1 and 100!')
    while True:
        guess = int(input('Your guess: '))
        if guess == secret:
            print('You won!')
            break
        elif guess < secret:
            print('Too low!')
        else:
            print('Too high!')