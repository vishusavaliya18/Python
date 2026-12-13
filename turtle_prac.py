import turtle

t = turtle.Turtle()
t.forward(100)
t.shape("turtle")
t.forward(100)
t.forward(100)
t.backward(150)
t.forward(100)
t.left(90)
t.forward(100)
t.forward(100)
t.right(90)
t.forward(100)
t.left(45)
t.forward(100)
t.left(90)
t.forward(100)
t.left(90)
t.speed(1)
t.forward(100)
t.left(90)
t.forward(50)
t.penup()
t.forward(50)
t.pendown()
t.forward(50)
t.pensize(1)

t.forward(100)
t.hideturtle()
t = turtle.Turtle()
t.goto(100, 50)
t = turtle.Turtle()
t.goto(100, 0)
t.goto(50, 100)
t.goto(0, 0)
t.penup()
t.goto(-100, 50)
t.pendown()
t.forward(200)
t.setheading(90)
t.left(90)
t.forward(50)
t.forward(100)
t.left(90)
t.forward(50)
print(t.position())
t.pencolor("red")
t.forward(100)
t.left(90)
t.pencolor("blue")
t.forward(100)
t.left(90)
t.pencolor("green")
t.forward(100)
t.pencolor("#04AA6D")
t.forward(100)
for i in range(4):
  t.forward(100)
  t.left(90)
for i in range(3):
  t.forward(100)
  t.left(120)
sides = 5

for i in range(sides):
  t.forward(80)
  t.left(360 / sides)
def polygon(sides, size):
  for i in range(sides):
    t.forward(size)
    t.left(360 / sides)

polygon(3, 80)
polygon(4, 80)
polygon(5, 80)
t.circle(50)
t.begin_fill()
for i in range(4):
  t.forward(100)
  t.left(90)
t.end_fill()
t.fillcolor("yellow")
t.begin_fill()
for i in range(4):
  t.forward(100)
  t.left(90)
t.end_fill()
t.color("red", "yellow")
t.begin_fill()
for i in range(3):
  t.forward(100)
  t.left(120)
t.end_fill()
t.write("Vishakha")
t.write("Vishakha",
        font=("Arial", 24, "normal"))
for i in range(5):
  t.forward(150)
  t.right(144)
for i in range(50):
  t.forward(i * 2)
  t.left(90)
t.pensize(2)

colors = ["red", "orange",
          "blue", "green"]

for i in range(100):
  t.pencolor(colors[i % 4])
  t.forward(i * 2)
  t.left(91)
  t.speed(0)

def square(size):
  for i in range(4):
    t.forward(size)
    t.left(90)

for i in range(36):
  square(90)
  t.left(10)
t.home()
turtle.done()