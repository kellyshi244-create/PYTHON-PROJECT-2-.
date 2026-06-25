import random

Levels = {
    '1': 'Easy',
    '2': 'Medium',
    '3': 'Hard'
}

print('*' * 10, 'NUMBER GUESSING GAME!!!', '*' * 10)
print('-' * 5, 'Levels!', '-' * 5)
print('1. Easy')
print('2. Medium')
print('3. Hard')

choice_level = input('Choose level: ')

if choice_level not in Levels:
    print('Invalid choice!')
    exit()

chosen_level = Levels[choice_level]

if chosen_level == 'Easy':
    attempts = 10
elif chosen_level == 'Medium':
    attempts = 7
else:  # Hard
    attempts = 5

correct_no = random.randint(1, 100)

def give_hint(correct_no):
    hint = correct_no - 5
    print(f'Hint! The correct number is close to {hint}')

while attempts > 0:
    guessed_no = int(input('Guess a number between 1 and 100: '))

    if guessed_no == correct_no:
        print('Correct! You win!')
        break

    elif guessed_no > correct_no:
        print('Too high!')

    else:
        print('Too low!')

    attempts -= 1

    if attempts > 0:
        print(f'You have {attempts} chances left.')

    if attempts == 3:
        give_hint(correct_no)

else:
    print(f'Game Over! The correct number was {correct_no}.')
