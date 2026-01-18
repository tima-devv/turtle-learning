import turtle
from turtle import *

def bottom_of_tree():   #function that draws bottom of the tree :)
  color('#6b492b')
  penup()
  goto(-150, -195)
  pendown()
  
  begin_fill()
  
  circle(100, extent=90)
  forward(150)
  right(90)
  forward(90)
  right(90)
  forward(150)
  circle(100, extent=90)
  backward(300)
  
  end_fill()

def top_of_tree(): #function that draws top part of tree :)
  xTree = -100
  yTree = 50
  color('#6fbe4a')
  fillcolor('#6fbe4a')
  
  for tree1 in range(2):
      penup()
      goto(xTree, 0)
      pendown()
  
      begin_fill()
      circle(70, extent=-360)
      end_fill()
  
      xTree = 100
  
  for tree2 in range(2):
      penup()
      goto(0, yTree)
      pendown()
      
      begin_fill()
      circle(75, extent=-360)
      end_fill()
  
      yTree = -30

def draw_fruits():
  #draw orange
  color('#ed7117')
  xFruit = -90
  yFruit = 2.5
  
  for i in range(3):
      penup()
      goto(xFruit, yFruit)
      pendown()
      begin_fill()
      circle(18)
      end_fill()
      xFruit +=90
      yFruit += 50
  
  #draw apple
  color('#c7372f')
  xFruit = 90
  yFruit = 2.5
  
  for i in range(2):
      penup()
      goto(xFruit, yFruit)
      pendown()
      begin_fill()
      circle(18)
      end_fill()
      xFruit = -90
      yFruit += 98
    

#Program with FUNCTIONS    
bottom_of_tree()
top_of_tree()
draw_fruits()
turtle.done()


