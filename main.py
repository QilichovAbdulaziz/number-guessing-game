import random 

print('Welcome to number guessing game')
print('Find a number from 1 to 100')
x = random.randint(1, 100)
while True:
    try:
        a = int(input('Guess the number: '))
    except:
        print('Please enter a number from 1 to 100')

    if a == x:
        print('Excelent found it')
        break
    elif a<x:
        print('Think bigger')
    else:
        print('Think lower')