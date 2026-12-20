import turtle

t = turtle.Turtle()
t.pensize(3)
t.speed(0)
turtle.bgcolor("black")

def move(x, y, col):
    t.penup(); t.goto(x, y); t.pendown()
    t.color(col)

# Square
t.color("blue")
for _ in range(4):
    t.forward(100); t.right(90)

# Triangle
move(-150, 0, "red")
for _ in range(3):
    t.forward(100); t.left(120)

# Circle
move(150, 0, "green")
t.circle(50)

# Star
move(-50, 200, "cyan")
for _ in range(5):
    t.forward(150); t.right(144)

# Rainbow Benzene
move(0, -200, "red")
colors = ['red', 'purple', 'blue', 'green', 'orange']
for x in range(60):
    t.pencolor(colors[x % 5])
    t.width(x // 10 + 1)
    t.forward(x)
    t.left(59)

turtle.done()
