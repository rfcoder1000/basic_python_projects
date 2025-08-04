import random

print("*** Random Number Generator ***")

minimum = int(input('min: '))
maximum = int(input('max: '))

while True:

    print(random.randint(minimum, maximum))

    order = input('Do you want to a) generate again, b) change numbers or c) quite? (a / b / c): ').lower()

    if order == 'a':
        continue
    elif order == 'b':
        minimum = int(input('min: '))
        maximum = int(input('max: '))
    elif order == 'c':
        break


