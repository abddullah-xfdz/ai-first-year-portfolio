import turtle


wind = turtle.Screen()#initialize a window

wind.title("ping pong ")#set the title of the window
wind.bgcolor("black")
wind.setup(width = 1000,height =800)#set the dimension of the window
wind.tracer(0) #stops the window from updating automatically

#madrab1
madrab1 = turtle.Turtle() #initialize a turtle object
madrab1.speed(0)#almadrab ythadth b ala speed
madrab1.shape("square")#shakl al madrab
madrab1.color("blue")# color of the madrab
madrab1.penup() #ma yrsamsh al madrab 7aga
madrab1.goto(-450,0)#the position of the madrab
madrab1.shapesize(stretch_wid =5,stretch_len = 1)#size of the madrab

#maradrab2
madrab2 = turtle.Turtle() #initialize a turtle object
madrab2.speed(0)#almadrab ythadth b ala speed
madrab2.shape("square")#shakl al madrab
madrab2.color("red")# color of the madrab
madrab2.penup() #ma yrsamsh al madrab 7aga
madrab2.goto(450,0)#the position of the madrab
madrab2.shapesize(stretch_wid =5,stretch_len = 1)#size of the madrab

#ball
ball = turtle.Turtle() 
ball.speed(0)
ball.shape("circle")
ball.color("white")
ball.penup()
ball.goto(0,0)
ball.dx = 0.2
ball.dy = 0.2



#functions

def madrab1_up  ():
    y = madrab1.ycor() #place of the madrab on y axis
    y +=30
    madrab1.sety(y)


def madrab1_down():
    y = madrab1.ycor() #place of the madrab on y axis
    y -=30
    madrab1.sety(y)
#####################################
def madrab2_up():
    y = madrab2.ycor() #place of the madrab on y axis
    y +=30
    madrab2.sety(y)

def madrab2_down():
    y = madrab2.ycor() #place of the madrab on y axis
    y -=30
    madrab2.sety(y)

#####################################
def move_ball():
    ball.setx(ball.xcor() + ball.dx) #ball start from 0 on x axis then move by dx=0.1
    ball.sety(ball.ycor() + ball.dy)#ball start from 0 on y axis then move by dy=-0.1



#keyboard binding

wind.listen() #tell the window to expect keyboard input

# to control madrab1 use w and s
wind.onkeypress(madrab1_up,"w") 
wind.onkeypress(madrab1_down,"s")


# to control madrab2 use up and down arrow keys
wind.onkeypress(madrab2_up,"Up")
wind.onkeypress(madrab2_down,"Down")

#main game loop

while True:
    wind.update() #update the window every time the loop runs
    #move the ball
    move_ball()
#top border =  400  
#bottom border = -400

    #ball come back from the top and bottom
    if ball.ycor() > 390:
        ball.sety(390)
        ball.dy *= -1
    if ball.ycor() < -355:
        ball.sety(-355)
        ball.dy *= -1

    #madrab cant pass the upper and lower border
    if madrab1.ycor() > 350:   
        madrab1.sety(350)
    if madrab1.ycor() < -350:
        madrab1.sety(-350)

    if madrab2.ycor() > 350:   
        madrab2.sety(350)  
    if madrab2.ycor() < -350:
        madrab2.sety(-350) 

    #right  border = 500
    #left border = -500
    
    #play again if one lose
    if ball.xcor() > 490: # ball passed the right border
        ball.goto(0,0) #come back to the center
        ball.dx *= -1 #reverse the ball direction // border will be like a wall
    
    if ball.xcor() < -490: #ball passed the left border
        ball.goto(0,0) #come back to the center
        ball.dx *= -1 #reverse the ball direction // border will be like a wall
    
    #come bwack from the madrab1
    if (ball.xcor() < -440 and ball.xcor() > -450) and (ball.ycor() < madrab1.ycor() + 50 and ball.ycor() > madrab1.ycor() -50):
        ball.setx(-440)
        ball.dx *= -1
    #come back from the madrab2
    if (ball.xcor() > 440 and ball.xcor() < 450) and (ball.ycor() < madrab2.ycor() + 50 and ball.ycor() > madrab2.ycor() -50):
        ball.setx(440)
        ball.dx *= -1

    

      




