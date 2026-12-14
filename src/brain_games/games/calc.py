import random

RULES = 'What is the result of the expression?'
OPERATIONS = ('+', '-', '*')
MIN_NUMBER = 1
MAX_NUMBER = 25


def calculate(num1, num2, operator):
    match operator:
        case '+':
            return num1 + num2
        case '-':
            return num1 - num2
        case '*':
            return num1 * num2
        case _:
            raise ValueError(f'Unknown operator: {operator}')


def generate_round():
    num1 = random.randint(MIN_NUMBER, MAX_NUMBER)
    num2 = random.randint(MIN_NUMBER, MAX_NUMBER)
    operator = random.choice(OPERATIONS)
    question = f'{num1} {operator} {num2}'
    correct_answer = str(calculate(num1, num2, operator))
    return question, correct_answer
