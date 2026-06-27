import pgzrun
import os
import time
import random

WIDTH=850
HEIGHT=650
Time=10
questions=[]
questionfile=r"C:\Users\Anika\OneDrive\Desktop\Python gamedeveloper course\Quizmaster\spellquestions.txt"

os.environ["SDL_VIDEO_CENTERED"]="1"

rectangleBlue= Rect(20,20,800,50)

def draw():
    screen.fill("light blue")
    screen.draw.filled_rect(rectangleBlue, "blue")
    rectangleQuest= Rect(20, 120, 600, 100)
    screen.draw.filled_rect(rectangleQuest, "red")
    rectangleTime= Rect(700, 120, 100, 100)
    screen.draw.filled_rect(rectangleTime, "red")
    rectangleSkip= Rect(700,270,100,350)
    screen.draw.filled_rect(rectangleSkip, "green")
    rectangleAns1= Rect(20,270,275,150)
    screen.draw.filled_rect(rectangleAns1, "orange")
    rectangleAns2= Rect(345,270, 275, 150)
    screen.draw.filled_rect(rectangleAns2, "orange")
    rectangleAns3= Rect(135,470,380,150)
    screen.draw.filled_rect(rectangleAns3, "orange")
    screen.draw.textbox("Welcome to Spellchecker!", rectangleBlue, color="white")
    screen.draw.textbox("Skip", rectangleSkip, color="white", angle=90)
    screen.draw.textbox(str(Time), rectangleTime, color="white")
    screen.draw.textbox(delquestions[0], rectangleQuest, color="white" )


def read():
    global questions
    file=open(questionfile,"r")
    for f in file:
        questions.append(f)
    file.close()
    print(questions)

def update():
    global rectangleBlue
    rectangleBlue.x= rectangleBlue.x-2
    if rectangleBlue.right<0:
        rectangleBlue.x=850

def read_questions():
    random.shuffle(questions)
    return questions.pop(0).split(",")

def time_up():
    global Time
    Time-=1
    if Time<1:
        Time=0



clock.schedule_interval(time_up, 1)
read()
delquestions=read_questions()
print(delquestions)


pgzrun.go()
