from turtle import Turtle, Screen
import random

screen = Screen()
screen.setup(width=800, height=600)

is_race_on=False
colors=["purple", "blue", "green", "yellow", "orange", "red"]
all_turtles=[]

y=100
for n in range(0,6):
    new_turtle = Turtle(shape="turtle")
    new_turtle.penup()
    new_turtle.color(colors[n])
    new_turtle.setpos(x=-300, y=y)
    all_turtles.append(new_turtle)
    y-=50

user_bet= screen.textinput(title="bet", prompt="Which turtle will win the race? Make a guess: ")
print(user_bet)

if user_bet:
    is_race_on=True

while is_race_on:
    for turtle in all_turtles:
        if turtle.xcor()>350:
            is_race_on = False
            winning_turtle= turtle.pencolor()
            if user_bet==winning_turtle:
                print(f"You've won! The {winning_turtle} turtle is the winner.")
            else:
                print(f"You've lost! The {winning_turtle} turtle is the winner.")

        random_pace= random.randint(0,10)
        turtle.forward(random_pace)

screen.exitonclick()
