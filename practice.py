import pgzrun
import os

os.environ["SDL_VIDEO_CENTERED"]="1"

WIDTH=850
HEIGHT=650

def draw():
    rectangleRed= Rect(20,20,800,50)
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

pgzrun.go()