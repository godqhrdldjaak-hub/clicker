import turtle
import math
import random
import time

# --------------------
# Screen Setup
# --------------------
screen = turtle.Screen()
screen.setup(700, 700)
screen.bgcolor("gray15")
screen.title("Top-Down Shooter")
screen.tracer(0)

# --------------------
# Game State
# --------------------
keys = {}
bullets = []
enemies = []

score = 0
lives = 3
game_over = False

last_time = time.perf_counter()
last_shot = 0
last_spawn = 0

# --------------------
# Player & HUD
# --------------------
player = turtle.Turtle()
player.shape("turtle")
player.color("lightgreen")
player.penup()

hud = turtle.Turtle()
hud.hideturtle()
hud.penup()
hud.color("white")
hud.goto(-330, 315)

game_over_text = turtle.Turtle()
game_over_text.hideturtle()
game_over_text.penup()
game_over_text.color("cyan")
game_over_text.goto(0, 0)

def update_hud():
    hud.clear()
    hud.write(f"Score: {score}   Lives: {lives}", align="left", font=("Arial", 16, "bold"))

update_hud()

# --------------------
# Input Handling
# --------------------
def set_key(k, state):
    keys[k] = state

for k in ["w", "a", "s", "d", "space", "r"]:
    screen.onkeypress(lambda k=k: set_key(k, True), k)
    screen.onkeyrelease(lambda k=k: set_key(k, False), k)

def aim_at_mouse(x, y):
    angle = math.degrees(math.atan2(y - player.ycor(), x - player.xcor()))
    player.setheading(angle)

def fire_bullet(x=None, y=None):
    global last_shot
    if game_over:
        return
    now = time.perf_counter()
    if now - last_shot < 0.18:
        return
    last_shot = now

    b = turtle.Turtle()
    b.shape("circle")
    b.color("yellow")
    b.shapesize(0.3, 0.3)
    b.penup()
    b.goto(player.xcor(), player.ycor())
    b.setheading(player.heading())
    bullets.append(b)

def reset_game():
    global score, lives, game_over, last_shot, last_spawn

    for b in bullets:
        b.hideturtle()
        b.clear()
    bullets.clear()

    for e in enemies:
        e.hideturtle()
        e.clear()
    enemies.clear()

    player.goto(0, 0)
    player.setheading(0)

    score = 0
    lives = 3
    game_over = False
    last_shot = 0
    last_spawn = time.perf_counter()

    game_over_text.clear()
    update_hud()

screen.getcanvas().bind("<Motion>", lambda event: aim_at_mouse(
    event.x - screen.window_width() // 2,
    screen.window_height() // 2 - event.y
))
screen.onclick(fire_bullet)
screen.listen()

# --------------------
# Enemy Spawning
# --------------------
def spawn_enemy():
    e = turtle.Turtle()
    e.shape("circle")
    e.color("red")
    e.shapesize(1.1, 1.1)
    e.penup()

    side = random.choice(["top", "bottom", "left", "right"])
    if side == "top":
        e.goto(random.randint(-330, 330), 360)
    elif side == "bottom":
        e.goto(random.randint(-330, 330), -360)
    elif side == "left":
        e.goto(-360, random.randint(-330, 330))
    else:
        e.goto(360, random.randint(-330, 330))

    enemies.append(e)

# --------------------
# Main Game Loop
# --------------------
def game_loop():
    global last_time, last_spawn, score, lives, game_over

    now = time.perf_counter()
    dt = min(now - last_time, 0.05)
    last_time = now

    if keys.get("r") and game_over:
        reset_game()

    if not game_over:
        speed = 240
        if keys.get("w") and player.ycor() < 330:
            player.sety(player.ycor() + speed * dt)
        if keys.get("s") and player.ycor() > -330:
            player.sety(player.ycor() - speed * dt)
        if keys.get("a") and player.xcor() > -330:
            player.setx(player.xcor() - speed * dt)
        if keys.get("d") and player.xcor() < 330:
            player.setx(player.xcor() + speed * dt)
        if keys.get("space"):
            fire_bullet()

        if now - last_spawn > 1.2:
            spawn_enemy()
            last_spawn = now

        for b in bullets[:]:
            b.forward(600 * dt)
            if abs(b.xcor()) > 360 or abs(b.ycor()) > 360:
                b.hideturtle()
                b.clear()
                bullets.remove(b)

        enemy_speed = 95 + (score * 2)
        for e in enemies[:]:
            angle = math.degrees(math.atan2(player.ycor() - e.ycor(), player.xcor() - e.xcor()))
            e.setheading(angle)
            e.forward(enemy_speed * dt)

            hit = False
            for b in bullets[:]:
                if b.distance(e) < 18:
                    b.hideturtle()
                    b.clear()
                    bullets.remove(b)
                    e.hideturtle()
                    e.clear()
                    enemies.remove(e)
                    score += 1
                    update_hud()
                    hit = True
                    break

            if hit:
                continue

            if e.distance(player) < 22:
                e.hideturtle()
                e.clear()
                enemies.remove(e)
                lives -= 1
                update_hud()
                if lives <= 0:
                    game_over = True
                    game_over_text.clear()
                    game_over_text.write(
                        "GAME OVER - Press R",
                        align="center",
                        font=("Arial", 32, "bold"),
                    )

    screen.update()
    screen.ontimer(game_loop, 16)

game_loop()
turtle.done()