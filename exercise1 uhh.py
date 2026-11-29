import random
import operator

# Supported operations
ops = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul
}

score = 0
rounds = 5

print("Welcome to the Math Quiz! Solve the problems as quickly as you can.\n")

for _ in range(rounds):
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

print(f"Game over! You scored {score} out of {rounds}.")

# def display_result(self):
        
#         # calculates the wrong count
#         wrong_count = self.data_size - self.correct
#         correct = f"Correct: {self.correct}"
#         wrong = f"Wrong: {wrong_count}"
        
#         # calcultaes the percentage of correct answers
#         score = int(self.correct / self.data_size * 100)
#         result = f"Score: {score}%"
        
#         # Shows a message box to display the result
#         mb.showinfo("Result", f"{result}\n{correct}\n{wrong}")


##############################
#############################################
####################################################

# from tkinter import *
# import random
# import operator
# def switching_frames(frame):
#     frame.tkraise()
# mathables = Tk()
# mathables.title('Math Quiz')
# mathables.geometry('400x400')

# score = 0
# questions = 10
# operatorsyay = {
#     "+": operator.add,
#     "-": operator.sub,
#     "*": operator.mul
# }

# print("Welcome to the Math Quiz! Solve the problems as quickly as you can.\n")


# for _ in range(questions):
#     a = random.randint(1, 10)
#     b = random.randint(1, 10)
#     symbol = random.choice(list(operatorsyay.keys()))
#     correct = operatorsyay[symbol](a, b)

#     print(f"What is {a} {symbol} {b}?")

#     try:
#         answer = int(input("> "))
#     except ValueError:
#         print("Invalid input. Counting as incorrect.\n")
#         continue

#     if answer == correct:
#         score += 1
#         print(f"Correct!\n")
#     else:
#         print(f"Wrong. The correct answer was {correct}.\n")

# print(f"Game over! You scored {score} out of {questions}.")

# mathables.mainloop()