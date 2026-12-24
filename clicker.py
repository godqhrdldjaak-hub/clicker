import turtle
import time
import random
from PIL import Image



last_time = time.perf_counter()
gameEnd = False

screen = turtle.Screen()
screen.setup(800, 600)
screen.title("game")
screen.tracer(0)


def create_sprite(shape, x, y, stretch_w=1, stretch_len=1, color="yellow"):
    sprite = turtle.Turtle()
    sprite.speed(0)
    sprite.shape(shape)
    sprite.color(color)
    sprite.shapesize(stretch_wid=stretch_w, stretch_len=stretch_len)
    sprite.penup()
    sprite.goto(x, y)
    return sprite



# Resize before registering (e.g., 24x24 px)
size = (48, 48)
img = Image.open("coin.jpg").convert("RGBA").resize(size, Image.Resampling.LANCZOS)
img.save("coin.gif")

screen.register_shape("coin.gif")
coin = create_sprite("coin.gif", 0,0)
coin.showturtle()

def game_loop():
    global last_time, gameEnd

    current_time = time.perf_counter()
    dt = current_time - last_time
    last_time = current_time
    screen.update()


game_loop()
turtle.done()