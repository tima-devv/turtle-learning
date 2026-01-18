from turtle import *
width(3)
color("#450920")

def wings():
  wing_angle_circle = 272
  wing_x = -90
  wing_y = -55
  wing_radius = 0
  
  left(90)
  
  fillcolor("#f26a8d")
  begin_fill()
  for i in range(2):
    goto(0,0)
    circle(60, wing_angle_circle)
    left(200)
    goto(wing_x,wing_y)
    circle(74, wing_angle_circle)
    right(200)
    wing_angle_circle = -254-27
    wing_x = 70
    wing_y = -55
  end_fill()
  
  
def body():
  goto(0,-25)
  right(80)
  
  #head + body
  fillcolor("#ffe97f")
  begin_fill()
  circle(30)
  left(190)
  circle(50)
  end_fill()
  
  penup()
  backward(5)
  right(80)
  forward(60)
  pendown()
  
  #left antenna 
  fillcolor("#450920")
  circle(90, 60)
  begin_fill()
  circle(5)
  end_fill()
  
  penup()
  left(20)
  backward(130)
  pendown()
  left(20)
  
  #right antenna
  begin_fill()
  circle(5)
  end_fill()
  circle(90, 60)
  
  

def face():
  penup()
  left(25)
  forward(25)
  pendown()
  
  for eye in range(2):
    begin_fill()
    circle(2.5)
    end_fill()
  
    penup()
    right(115)
    forward(25)
    pendown()


def blush():
  penup()
  right(170)
  forward(40)
  pendown()
  
  for blush in range(2):
    color("#ff8fab")
    fillcolor("#ff8fab")
    begin_fill()
    circle(3)
    end_fill()
    
    penup()
    left(105)
    forward(30)
    pendown()


#PROGRAM!!!

wings()
body()
face()
blush()
hideturtle()

  
  
  
  
