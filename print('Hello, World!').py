#print('Hello, World!')
import turtle

t = turtle.Turtle()
t.speed(10)
turtle.colormode(255)

# 脸
t.penup()
t.goto(0, -100)
t.pendown()
t.circle(100)

# 左眼
t.penup()
t.goto(-40, 20)
t.pendown()
t.circle(15)

# 右眼
t.penup()
t.goto(40, 20)
t.pendown()
t.circle(15)

# 嘴巴
t.penup()
t.goto(-30, -30)
t.pendown()
t.setheading(-60)
t.circle(30, 120)

# 头发
t.pensize(3)
t.penup()
t.goto(0, 100)
t.pendown()
t.goto(-70, 180)
t.penup()
t.goto(0, 100)
t.pendown()
t.goto(70, 180)

t.penup()
t.goto(-100, 50)
t.pendown()
t.goto(-100, -50)
t.penup()
t.goto(100, 50)
t.pendown()
t.goto(100, -50)

t.hideturtle()
turtle.done()