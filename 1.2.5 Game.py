#1.2.5 Game
#-----import statements-----
import turtle as trtl
import random as rand

#-----game configuration----
target = trtl.Turtle()
target.color("red")
target.shape("circle")
target.pensize(5)
target.penup()
target.goto(100, 0)

go = trtl.Turtle()
go.color("blue")
go.shape("turtle")
go.pensize(15)
go.speed(-50)
go.penup()
go.goto(-100,0)


wn = trtl.Screen()
wn.bgcolor("forestgreen")
wn.setup(500, 500)

#----game functions-----
trtl.bgcolor("forestgreen")
trtl.hideturtle()
go.speed(0)
keys = {"Up": False, "Down": False, "Left": False, "Right": False}
score = 0
font_setup = ("Arial", 16, "bold")
score_writer = trtl.Turtle()
score_writer.ht() # Hide the turtle so only text shows
score_writer.penup()
score_writer.goto(-230, 210) # Moved to top-left for better visibility
score_writer.write("Score: 0", font=font_setup)
#-----game configuration------
def change_position():
    new_xpos = rand.randint(-200, 200)
    new_ypos = rand.randint(-200, 200)
    target.goto(new_xpos, new_ypos)

def check_collision():
    # Check if 'go' is close to 'target'
    if go.distance(target) < 20:
        change_position()
        update_score()

score = 0
font_setup = ("Arial", 16, "normal")
def update_score():
    global score
    score += 1
    score_writer.clear()
    score_writer.write("Score: " + str(score), font=font_setup)

keys = {"Up": False, "Down": False, "Left": False, "Right": False}

#----game functions-----

def change_position():
    new_xpos = rand.randint(-200, 200)
    new_ypos = rand.randint(-200, 200)
    target.goto(new_xpos, new_ypos)

def check_collision():
    # Check if 'go' is close to 'target'
    if go.distance(target) < 20:
        change_position()
        update_score()

def game_loop():
    if keys["Up"]:
        go.setheading(90)
        go.forward(5)
    if keys["Down"]:
        go.setheading(270)
        go.forward(5)
    if keys["Left"]:
        go.setheading(180)
        go.forward(5)
    if keys["Right"]:
        go.setheading(0)
        go.forward(5)
    check_collision()
    
    # Run loop again in 20 milliseconds
    wn.ontimer(game_loop, 20)

# Functions to update the key 
def up_p(): keys["Up"] = True
def up_r(): keys["Up"] = False
def down_p(): keys["Down"] = True
def down_r(): keys["Down"] = False
def left_p(): keys["Left"] = True
def left_r(): keys["Left"] = False
def right_p(): keys["Right"] = True
def right_r(): keys["Right"] = False

#-----Events-----
wn.onkeypress(up_p, "Up")
wn.onkeyrelease(up_r, "Up")
wn.onkeypress(down_p, "Down")
wn.onkeyrelease(down_r, "Down")
wn.onkeypress(left_p, "Left")
wn.onkeyrelease(left_r, "Left")
wn.onkeypress(right_p, "Right")
wn.onkeyrelease(right_r, "Right")

wn.listen()

# Start the game loop
game_loop()

wn.mainloop()