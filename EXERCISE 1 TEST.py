from tkinter import *
import random
import operator
def switching_frames(frame):
    frame.tkraise()
mathables = Tk()
mathables.title('Math Quiz')
mathables.geometry('400x400')

score = 0
questions = 10
operatorsyay = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul
}

print("Welcome to the Math Quiz! Solve the problems as quickly as you can.\n")


def makeQuestion():
    for _ in range(questions):
        numerouno = random.randint(1, 10)
        numerodos = random.randint(1, 10)
        symbol = random.choice(list(operatorsyay.keys()))
        correct = operatorsyay[symbol](numerouno, numerodos)

    print(f"What is {numerouno} {symbol} {numerodos}?")

    try:
        answer = int(input("> "))
    except ValueError:
        print("Invalid input.\n")
        return #not continue

    if answer == correct:
        score += 1
        print(f"Correct!\n")
    else:
        print(f"Incorrect. The correct answer was {correct}.\n")

print(f"Quiz ended! You scored {score} out of {questions}.")

################### now to make the gui

# home frame YAY YEAAAAHHHH
homeframe = Frame(mathables,bg="#F5E1FB")
home_label = Label(homeframe,text="Math Quiz!",font=('Roboto',20),bg="#503B58",
                   fg="#FFFFFF",padx=20,pady=10)
home_label.place(x=200,y=20)
homeleftframe = Frame(homeframe,bg="#503B58")
homeleftframe.pack(side=LEFT,fill=Y)
difficultyeasy = Button(homeleftframe,text="Easy",font=('Roboto',15),fg="#FFFFFF",bg="#503B58",
                        command=lambda:switching_frames(easyframe),width=12)
difficultyeasy.pack(padx=20,pady=20)
difficultymedium = Button(homeleftframe,text="Medium",font=('Roboto',15),fg="#FFFFFF",bg="#503B58",
                          command=lambda:switching_frames(mediumframe),width=12)
difficultymedium.pack(padx=20, pady=20)
difficultyhard = Button(homeleftframe,text="Hard",font=('Roboto',15),fg="#FFFFFF",bg="#503B58",
                        command=lambda:switching_frames(hardframe),width=12)
difficultyhard.pack(padx=20,pady=20)
homeframe.place(x=0,y=0,width=400,height=400)

# easy questions
easyframe = Frame(mathables,bg="#FFFFFF")
easy_label = Label(easyframe,text="Easy Maths!",font=('Roboto',20),
                   fg="#503B58",bg="#FFFFFF",pady=8)
easy_label.grid(row=0,column=0)
# questions here


# returnB = Button(easyframe,text="Return",font=('Roboto',10),fg="#FFFFFF",bg="#503B58",
#                 command=lambda:switching_frames(homeframe),width=12) # button to return to home frame
# returnB.grid
easyframe.place(x=0,y=0,width=400,height=400)

# medium questions
mediumframe = Frame(mathables,bg="#FFFFFF")
med_label = Label(mediumframe,text="Math Quiz - Medium Difficulty",font=('Roboto',20),
                   fg="#503B58",bg="#FFFFFF",pady=8)
med_label.pack()
meddivider = Frame(mediumframe,bg="#503B58",width=10)
meddivider.pack(fill=X,pady=(0,15))
# questions here
Label(mediumframe,text="2) 52 + 15 equals?",font=('Roboto',15),fg="#503B58",bg="#FFFFFF").pack(anchor=W,padx=15)

Label(mediumframe,text="(this is technically not medium but hi!)",font=('Roboto',10),fg="#A785B5",
      bg="#FFFFFF").pack(anchor=W,pady=(2,7),padx=15)
returnB = Button(mediumframe,text="Return",font=('Roboto',10),fg="#FFFFFF",bg="#503B58",
                command=lambda:switching_frames(homeframe),width=12) # button to return to home frame
returnB.pack(padx=20)
mediumframe.place(x=0,y=0,width=400,height=400)

# hard questions
hardframe = Frame(mathables,bg="#FFFFFF")
hard_label = Label(hardframe,text="Math Quiz - Hard Difficulty",font=('Roboto',20),
                   fg="#503B58",bg="#FFFFFF",pady=8)
hard_label.pack()
harddivider = Frame(hardframe,bg="#503B58",width=10)
harddivider.pack(fill=X,pady=(0,15))

switching_frames(homeframe)
mathables.mainloop()