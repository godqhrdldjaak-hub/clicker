import os
import random
import time
import turtle
from PIL import Image

last_time = time.perf_counter()
game_end = False

screen = turtle.Screen()
screen.setup(800, 600)
screen.title("game")
screen.tracer(0)

# Convert JPG to GIF if needed (turtle GIF shapes work best small, e.g., 32x32)
coin_gif = "coin.gif"
if os.path.exists("coin.jpg"):
    img = Image.open("coin.jpg").convert("RGBA").resize((32, 32))
    # Convert to paletted GIF for broad Tk/turtle compatibility
    img.convert("P", palette=Image.ADAPTIVE).save(coin_gif)
    screen.register_shape(coin_gif)
    coin_shape = coin_gif
else:
    coin_shape = "circle"

# Create the coin sprite
coin = turtle.Turtle()
coin.shape(coin_shape)
coin.penup()
if coin_shape == "circle":
    coin.color("gold")
coin.goto(random.randint(-350, 350), random.randint(-250, 250))


def game_loop():
    global last_time, game_end

    if game_end:
        screen.update()
        return

    current_time = time.perf_counter()
    dt = current_time - last_time
    last_time = current_time

    # Example frame update: gentle bobbing motion using dt
    new_y = coin.ycor() + (20 * dt)
    if new_y > 260:
        new_y = -260
    coin.sety(new_y)

    screen.update()
    screen.ontimer(game_loop, 16)  # ~60 FPS


game_loop()
turtle.done()