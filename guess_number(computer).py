import random

def guess():
    print('Choose a range for computer to guess')
    low = int(input('min: '))
    high = int(input('max: '))
    attempts = 0
    while True:
        guess = random.randint(low, high)
        attempts += 1
        answer = input(f'Computer guessed {guess} if it correct, low or high (c / l / h)? : ')
        if answer == 'c':
            break
        elif answer == 'l':
            low = guess + 1
        elif answer == 'h':
            high = guess - 1

    return attempts

attempts = guess()
print(f'Computer find the number in {attempts} attempts')


