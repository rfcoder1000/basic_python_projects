import random

def guess_number():
    attempts = 0
    number = random.randint(1, 100)
    low = 1
    high = 100


    while True:
        guess = int(input(f"Guess a number between {low} and {high}: "))

        attempts += 1
        if guess == number:
            break
        elif guess < number:
            print('too low')
            low = guess + 1
        elif guess > number:
            print('too high')
            high = guess - 1
    return attempts, number

attempts, number = guess_number()
print('Congrats! You guessed {} in {} tries!'.format(number, attempts))