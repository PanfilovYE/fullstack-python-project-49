import random

import prompt

RULE = 'Answer "yes" if the number is even, otherwise answer "no".'
MIN_NUMBER = 1
MAX_NUMBER = 100
ROUNDS_COUNT = 3


def is_even(number: int) -> bool:
    return number % 2 == 0


def run_game() -> None:
    print('Welcome to the Brain Games!')
    name = prompt.string('May I have your name? ')
    print(f'Hello, {name}!')
    print(RULE)

    for _ in range(ROUNDS_COUNT):
        number = random.randint(MIN_NUMBER, MAX_NUMBER)
        print(f'Question: {number}')
        answer = prompt.string('Your answer: ')
        correct_answer = 'yes' if is_even(number) else 'no'

        if answer != correct_answer:
            print(
                f"'{answer}' is the wrong answer ;(. "
                f"The correct answer was '{correct_answer}'."
            )
            print(f"Let's try again, {name}!")
            return

        print('Correct!')

    print(f'Congratulations, {name}!')
