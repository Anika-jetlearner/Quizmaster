import pgzrun
import os
import time
import random

os.environ["SDL_VIDEO_CENTERED"]="1"

WIDTH=850
HEIGHT=650
rectangleRed= Rect(20,20,800,50)
rectangleAns1= Rect(20, 270, 275, 150)
rectangleAns2= Rect(345, 270, 275, 150)
rectangleAns3= Rect(20, 470, 275, 150)
rectangleAns4= Rect(345, 470, 275, 150)
rectangleSkip= Rect(700, 270, 100, 350 )
score=0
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
    #rectangleSkip= Rect(700, 270, 100, 350 )
    screen.draw.filled_rect(rectangleSkip, "dark green")
    #rectangleAns1= Rect(20, 270, 275, 150)
    screen.draw.filled_rect(rectangleAns1, "dark orange")
    #rectangleAns2= Rect(345, 270, 275, 150)
    screen.draw.filled_rect(rectangleAns2, "dark orange")
    #rectangleAns3= Rect(20, 470, 275, 150)
    screen.draw.filled_rect(rectangleAns3, "dark orange")
    #rectangleAns4= Rect(345, 470, 275, 150)
    screen.draw.filled_rect(rectangleAns4, "dark orange")
    screen.draw.textbox("Welcome to quizmaster!", rectangleRed, color="white")
    screen.draw.textbox("Skip", rectangleSkip, color="white", angle=90, shadow=(0.7,0.7), scolor="dim grey")
    screen.draw.textbox(str(Time), rectangleTime, color="white")
    screen.draw.textbox(delquestions[0], rectangleQuest, color="white" )
    screen.draw.textbox(delquestions[1], rectangleAns1, color="white" )
    screen.draw.textbox(delquestions[2], rectangleAns2, color="white" )
    screen.draw.textbox(delquestions[3], rectangleAns3, color="white" )
    screen.draw.textbox(delquestions[4], rectangleAns4, color="white" )

   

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

def skip():
    global Time
    global delquestions
    if len(questions)>0:
        delquestions=read_questions()
        Time=10

    else:
        wrong_answer()


def wrong_answer():
    global Time
    global delquestions
    Gameover=f"Game Over! Your score is {score}"
    delquestions=[Gameover, "-", "-", "-", "-", 7]
    Time=0

def correct_answer():
    global score
    global Time
    global delquestions
    if len(questions)>0:
        delquestions=read_questions()
        score+=1
        Time=10

    else:
        wrong_answer()


def on_mouse_down(pos):
    if rectangleAns1.collidepoint(pos):
        if int(delquestions[5])==1:
            correct_answer()

        else:
            wrong_answer()
    elif rectangleAns2.collidepoint(pos):
        if int(delquestions[5])==2:
            correct_answer()
        else:
            wrong_answer()

    elif rectangleAns3.collidepoint(pos):
        if int(delquestions[5])==3:
            correct_answer()
        else:
            wrong_answer()
    

    elif rectangleAns4.collidepoint(pos):
        if int(delquestions[5])==4:
            correct_answer()
        else:
            wrong_answer()
    elif rectangleSkip.collidepoint(pos):
        skip()


clock.schedule_interval(time_up, 1)
#
read()
delquestions=read_questions()

print(delquestions)
#print(delanswers)
pgzrun.go()

#finish game(score) + spell checker update