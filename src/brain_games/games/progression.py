import random

RULES = 'What number is missing in the progression?'
PROGRESSION_LENGTH = 10


def generate_progression(start, step, length):
    return [str(start + i * step) for i in range(length)]


def generate_round():
    start = random.randint(1, 50)
    step = random.randint(1, 10)
    progression = generate_progression(start, step, PROGRESSION_LENGTH)

    hidden_index = random.randint(0, PROGRESSION_LENGTH - 1)
    correct_answer = progression[hidden_index]
    progression[hidden_index] = '..'

    question = ' '.join(progression)
    return question, correct_answer
