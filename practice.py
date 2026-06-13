import pgzrun
import os
import time
import random

os.environ["SDL_VIDEO_CENTERED"]="1"

WIDTH=850
HEIGHT=650
rectangleRed= Rect(20,20,800,50)
Time=10
questions=[]
questionfile=r"C:\Users\Anika\OneDrive\Desktop\Python gamedeveloper course\Quizmaster\questions1.txt"
def draw():
    screen.fill("black")
    #rectangleRed= Rect(20,20,800,50)
    screen.draw.filled_rect(rectangleRed, "red")
    rectangleQuest= Rect(20, 120, 600, 100)
    screen.draw.filled_rect(rectangleQuest, "dark blue")
    rectangleTime= Rect(700, 120, 100, 100)
    screen.draw.filled_rect(rectangleTime, "dark blue")
    rectangleSkip= Rect(700, 270, 100, 350 )
    screen.draw.filled_rect(rectangleSkip, "dark green")
    rectangleAns1= Rect(20, 270, 275, 150)
    screen.draw.filled_rect(rectangleAns1, "dark orange")
    rectangleAns2= Rect(345, 270, 275, 150)
    screen.draw.filled_rect(rectangleAns2, "dark orange")
    rectangleAns3= Rect(20, 470, 275, 150)
    screen.draw.filled_rect(rectangleAns3, "dark orange")
    rectangleAns4= Rect(345, 470, 275, 150)
    screen.draw.filled_rect(rectangleAns4, "dark orange")
    screen.draw.textbox("Welcome to quizmaster!", rectangleRed, color="white")
    screen.draw.textbox("Skip", rectangleSkip, color="white", angle=90, shadow=(0.7,0.7), scolor="dim grey")
    screen.draw.textbox(str(Time), rectangleTime, color="white")
    screen.draw.textbox(delquestions[0], rectangleQuest, color="white" )

def read():
    global questions
    file=open(questionfile,"r") 
        
       
    for f in file:
        questions.append(f)
        print(f)
    file.close()
    print(questions)

def update():
    global rectangleRed
    rectangleRed.x= rectangleRed.x-2
    if rectangleRed.right<0:
        rectangleRed.x=850

def read_questions():
    random.shuffle(questions)
    return questions.pop(0).split(",")
   

  


def time_up():
    global Time
    Time-=1
    if Time<1:
        Time=0

clock.schedule_interval(time_up, 1)
#
read()
delquestions=read_questions()
print(delquestions)
pgzrun.go()

#display answers and update is spellchecker and spellchecker questions and quiz master answers