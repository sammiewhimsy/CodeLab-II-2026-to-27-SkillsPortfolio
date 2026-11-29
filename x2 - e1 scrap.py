# from tkinter import *
import random
import operator
# def switching_frames(frame):
#     frame.tkraise()
# mathables = Tk()
# mathables.title('Math Quiz')
# mathables.geometry('400x400')

score = 0
questions = 10
ops = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul
}

print("Welcome to the Math Quiz! Solve the problems as quickly as you can.\n")

for _ in range(questions):
    a = random.randint(1, 10)
    b = random.randint(1, 10)
    symbol = random.choice(list(ops.keys()))
    correct = ops[symbol](a, b)

    print(f"What is {a} {symbol} {b}?")

    try:
        answer = int(input("> "))
    except ValueError:
        print("Invalid input. Counting as incorrect.\n")
        continue

    if answer == correct:
        score += 1
        print(f"Correct!\n")
    else:
        print(f"Wrong. The correct answer was {correct}.\n")

print(f"Game over! You scored {score} out of {questions}.")

# mathables.mainloop()