import turtle

turtle.Screen().bgcolor("White")

sc = turtle.Screen()
sc.setup(600, 600)

turtle.title("Welcome to turtle Window")

board = turtle.Turtle()

for i in range(9):
    board.forward(200)
    board.left(144) 
