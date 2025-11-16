import turtle
import random
import math

# Символи писанок
SYMBOLS = {
    "sun": lambda t, r: t.circle(r),
    "star": lambda t, r: [t.forward(r), t.left(144) for _ in range(5)],
    "wave": lambda t, r: [t.circle(r//2, 90), t.circle(-r//2, 90) for _ in range(3)],
    "meander": lambda t, r: [t.forward(r), t.left(90) for _ in range(4)]
}

COLORS = ["#FFD700", "#C8102E", "#000000", "#FFFFFF", "#228B22"]

def draw_symbol(t, symbol, size):
    t.color(random.choice(COLORS))
    t.begin_fill() if symbol in ["sun", "star"] else None
    SYMBOLS[symbol](t, size)
    t.end_fill() if symbol in ["sun", "star"] else None

def generate_pysanka():
    screen = turtle.Screen()
    screen.setup(600, 700)
    screen.bgcolor("#FFF8DC")
    screen.title("ПИСАНКА — УКРАЇНСЬКЕ МИСТЕЦТВО")
    
    t = turtle.Turtle()
    t.speed(0)
    t.width(2)
    
    # Основа яйця
    t.penup()
    t.goto(0, -200)
    t.pendown()
    t.color("#8B4513")
    t.begin_fill()
    t.circle(200, 180)
    t.circle(100, 180)
    t.circle(-200, 180)
    t.circle(-100, 180)
    t.end_fill()
    
    # Центральна смуга
    t.penup()
    t.goto(-180, 0)
    t.pendown()
    t.color("#C8102E")
    t.width(8)
    t.forward(360)
    
    # Символи
    positions = [(-100, 100), (100, 100), (-100, -100), (100, -100), (0, 0)]
    symbols = ["sun", "star", "wave", "meander", "sun"]
    for (x, y), sym in zip(positions, symbols):
        t.penup()
        t.goto(x, y)
        t.pendown()
        draw_symbol(t, sym, 30)
    
    # Орнамент по краю
    t.penup()
    t.goto(0, 150)
    t.setheading(0)
    for _ in range(36):
        draw_symbol(t, "star", 15)
        t.penup()
        t.forward(20)
        t.pendown()
        t.left(10)
    
    # Підпис
    t.penup()
    t.goto(0, -300)
    t.color("#000")
    t.write("Христос Воскрес! Воістину Воскрес!", align="center", font=("Arial", 16, "bold"))
    
    screen.exitonclick()

def main():
    print("ГЕНЕРАТОР ПИСАНОК")
    print("Традиційні українські візерунки")
    generate_pysanka()

if __name__ == "__main__":
    main()
