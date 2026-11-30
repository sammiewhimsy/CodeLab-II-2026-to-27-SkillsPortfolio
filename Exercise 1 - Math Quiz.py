from tkinter import *
from random import randint,choice
mathables = Tk()
mathables.title("Math Quiz")
mathables.geometry("400x400")

#############################################

question = StringVar()
answer = IntVar()
useranswer = StringVar()
result = StringVar()
roundnumber = StringVar()
score = IntVar()
daround = IntVar()
level = StringVar()
difficultylevel = {"Easy": (1, 10), "Medium": (10, 50), "Hard": (20, 80)}

# OK SO FOR STRINGVAR() AND INTVAR()
# hi, it's Samantha!!!!!!! ok so like. stringvar makes it easier to update and clear stuff
# and uhhh maybe even for the input as well, but yeah.
# intvar so the program keeps the int values and uhh doesn't struggle with. whatever goes
# on in the back. erm i should explain better later...

def DaQuizOfAllTiem(): # these are for the questions !
    lownumba, highnumba = difficultylevel[level.get()]
    numerouno = randint(lownumba, highnumba) # the first number from the two in the quiz!
    numerodos = randint(lownumba, highnumba) # the second number from the two in the quiz!!
                # ok so like it picks a number from the given difficulty range!
                # i.e. Easy: low = 1 + high = 10 ! yay!
    operatorbeam = choice(["+", "-", "*"])
    daround.set(daround.get() + 1)
    roundnumber.set(f"Round {daround.get()}/10") # shows the current number of the round or
                                                # if the user has finished the quiz!
    question.set(f"{numerouno} {operatorbeam} {numerodos} equals?") # the question!!!!!!
    answer.set(eval(f"{numerouno}{operatorbeam}{numerodos}")) # evaluates the answer!
    useranswer.set("") # it;s like this so there won't be text in the entry widget :)

def open_level(lebelap, frame): # to switch frames and pick levels !
    level.set(lebelap) # like that five four three two one let's go level up song haha i'm funny
    score.set(0) # this sets the initial score to zero!
    daround.set(0) # okay so if i do 1, it goes to 2... so it's 0... yay!
    result.set("") # this is for the text that tells the user if they are correct or incorrect!
                    # it's blank here since it'd be awkward to show one or the other when the
                    # user hasn't even answered...
    DaQuizOfAllTiem()
    frame.tkraise() # raaaaaise the frame!

def check(): # this checks answers and also handles the progress of rounds in the quiz !
    if daround.get() > 10: # so we don't go over 10 rounds !
        return
    try:
        if int(useranswer.get()) == answer.get(): # gets users input...
            score.set(score.get() + 1) # adds score if correct!
            result.set("Correct!")
        else:
            result.set(f"Incorrect. :(")
    except ValueError:
        result.set("Int values only!") # the entry widget only accepts int values, and will
                                        # consider anything else wrong. incorrectbuzzer
    if daround.get() == 10: # 10 is the set number for the rounds, and this is for if the
                            # user reaches round 10!
        roundnumber.set("Finished!!!")
        question.set(f"Final Score: {score.get()}/10") # displays the score after getting it!
    else:
        DaQuizOfAllTiem()

#############################################

# HOME FRAME!!! #

homeframe = Frame(mathables,bg="#F5E1FB")
homeframe.place(x=0,y=0,width=400,height=400)
homeframeleftside = Frame(homeframe,bg="#503B58")
homeframeleftside.pack(side=LEFT,fill=Y)
Label(homeframe,text="Math Quiz!",font=("Roboto", 20),bg="#503B58",
      fg="white",padx=15,pady=8).pack(pady=40)

#############################################

for diff in difficultylevel: # loops the three difficulties so i don't need to add it 3 times... nice!
    daquiz = Frame(mathables,bg="white")
    daquiz.place(x=0,y=0,width=400,height=400)
    difficultylabel = Label(daquiz,text=f"{diff} Difficulty",font=("Roboto", 18),
                            fg="#503B58",bg="white",pady=8)
    difficultylabel.pack()
    roundnumbalabelwoah = Label(daquiz,textvariable=roundnumber,font=("Roboto", 12, "bold"),
                                fg="#503B58",bg="white")
    roundnumbalabelwoah.pack()
    dividerwoohoo = Frame(daquiz,bg="#503B58",width=10)
    dividerwoohoo.pack(fill=X,pady=15)
    spookymathquestionhere = Label(daquiz,textvariable=question,font=("Roboto", 16), 
                                   fg="#503B58",bg="white")
    spookymathquestionhere.pack(pady=12)
    wonderfulanswersgohere = Entry(daquiz,textvariable=useranswer,font=("Roboto", 14),width=10,
                                   justify="center")
    wonderfulanswersgohere.pack(pady=5)
    releasethebeast = Button(daquiz,text="Submit",font=("Roboto", 12),fg="white",bg="#503B58",
                             command=check)
    releasethebeast.pack(pady=(10,0))
    resultsherewoah = Label(daquiz,textvariable=result,font=("Roboto", 12),fg="#A785B5",
                            bg="white")
    resultsherewoah.pack(pady=(15))
    dividerwoohoo = Frame(daquiz,bg="#503B58",width=10)
    dividerwoohoo.pack(fill=X,pady=(0,10))
    returnbubbon = Button(daquiz,text="Return",font=("Roboto", 10),fg="white",bg="#503B58",
                          command=homeframe.tkraise)
    returnbubbon.pack(pady=10)

    difficultyselection = Button(homeframeleftside,text=diff,font=("Roboto", 15),fg="white",bg="#503B58",
                        width=12,command=lambda l=diff,fr=daquiz:open_level(l, fr))
    difficultyselection.pack(padx=20, pady=20)

homeframe.tkraise()
mathables.mainloop()