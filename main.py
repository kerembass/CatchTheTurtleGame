#libraries
import turtle
import time
import random
import math


#screen setting
drawing_board=turtle.Screen()
drawing_board.bgcolor("blue")
drawing_board.title("CatchTheTurtle")



#main turtle
turtle_instance=turtle.Turtle()
turtle_instance.shape("turtle")
turtle_instance.color("black","red")
turtle_instance.shapesize(1.5,1.5)
turtle_instance.speed(0)
turtle_instance.penup()
turtle_instance.hideturtle()

#score turtle
score=0
score_writer=turtle.Turtle()
score_writer.hideturtle()
score_writer.penup()
score_writer.goto(-drawing_board.window_width()//2+100,drawing_board.window_height()//2-40)
score_writer.color("white","white")
score_writer.write(f"Score: {score}",align="left",font=("Arial",14,"bold"))

#epilogue turtle
printer=turtle.Turtle()
printer.hideturtle()
printer.penup()

#start turtle
button=turtle.Turtle()
button.hideturtle()
button.penup()
button.color("yellow","black")
button.goto(0,100)
button.write("Press Space to Start", align="center", font=("Arial", 24, "bold"))

#time turtle
timer_writer=turtle.Turtle()
timer_writer.hideturtle()
timer_writer.penup()
timer_writer.goto(0,drawing_board.window_height()//2-40)
timer_writer.color("white","white")

#time setting
duration=30
start_time=None

#the gam funcs

def increase_score(x,y):
    global score
    score+=1
    score_writer.clear()
    score_writer.write(f"Score: {score}",align="left",font=("Arial",14,"bold"))


def update_game():
    global start_time
    elapsed=time.time()- start_time
    remaining=max(0,math.ceil(duration-elapsed))

    timer_writer.clear()
    timer_writer.write(f"Time: {remaining}",align="center",font=("Arial",14,"bold"))

    if elapsed<=duration:
        x=random.randint(-200,200)
        y=random.randint(-150,150)
        turtle_instance.hideturtle()
        turtle_instance.goto(x,y)
        turtle_instance.showturtle()
        drawing_board.ontimer(update_game,600)
    else:
        #epilogue func
        turtle_instance.hideturtle()
        alt_y=-drawing_board.window_height()//2+30
        turtle_instance.goto(0,alt_y)
        printer.write("Time is up!",align="center",font=("Arial",25,"bold"))
def start_game():
    global score
    global start_time
    score=0
    score_writer.clear()
    score_writer.write(f"Score: {score}",align="left",font=("Arial",14,"bold"))

    printer.clear()
    timer_writer.clear()
    button.clear()
    start_time=time.time()
    update_game()
#when you click on the turtle your score will increase
turtle_instance.onclick(increase_score)

#click func
drawing_board.listen()
drawing_board.onkey(start_game,"space")

#finish
turtle.mainloop()






