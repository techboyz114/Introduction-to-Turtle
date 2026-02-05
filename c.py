import turtle
sc=turtle.Screen()
sc.setup(400,300)
sc.bgcolor("black")
sc.title("Welcome to Turtle Window")
T=turtle.Turtle()
colors = ['red', 'blue', 'green', 'yellow', 'purple', 'orange']
T.speed('fastest')
T.hideturtle()
while True:
    i=0
    for x in range(200):
        T.pencolor(colors[i])
        if i<(len(colors)-1):
            i=i+1
else:
    i=0
    T.width(x/100+1)
    T.forward(x)
    T.left(59)