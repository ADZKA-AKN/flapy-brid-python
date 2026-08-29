import ctypes
import os
import random

# Memaksa Windows untuk pakai resolusi asli (High DPI aware)
try:
    ctypes.windll.user32.SetProcessDPIAware()
except:
    pass


WIDTH = 360
HEIGHT = 630
TITLE = "Flappy Bird"

bird_images = ["bird0", "bird1", "bird2"]
frame = 0

bird = Actor("bird0", (75, 250))

ground = Actor("ground", (WIDTH / 2, HEIGHT - 30))

bottom = Actor("bottom", (WIDTH + 5, HEIGHT - 3))
top = Actor("top", (WIDTH + 5, 0))
is_game_over = False
score = 0
pipe_passed = False


gravity = 0.5
velocity = 0
pipe_speed = 2.5
pipe_gap = 170


def reset_pipes():
    global pipe_passed

    pipe_x = WIDTH + 40
    gap_center = random.randint(180, 390)
    top.x = pipe_x
    top.bottom = gap_center - pipe_gap // 2
    bottom.x = pipe_x
    bottom.top = gap_center + pipe_gap // 2
    pipe_passed = False


reset_pipes()


def update():
    global frame, velocity, is_game_over, score, pipe_passed

    if is_game_over:
        return
    
    frame += 1
    bird.image = bird_images[frame // 5 % 3]

    if keyboard.space:
        velocity = -7

    velocity += gravity
    bird.y += velocity

    top.x -= pipe_speed
    bottom.x -= pipe_speed
    if not pipe_passed and bottom.right < bird.left:
        score += 1
        pipe_passed = True

    if bottom.right < 0:
        reset_pipes()

    if bird.colliderect(top) or bird.colliderect(bottom):
        is_game_over = True
        bird.image = bird_images[0]

    if bird.y > 520:    
        bird.y = 520
        velocity = 0
        bird.image = bird_images[0]
        is_game_over = True

    
        


def draw():
    screen.blit("background", (0, 0))
    bird.draw()
    top.draw()
    bottom.draw()
    ground.draw()
    screen.draw.text("Score: " + str(score),
        center=(WIDTH / 2, 40),
        fontsize=36,
        color="white")
    screen.draw.text("Press ESC to exit",
        center=(WIDTH / 2, HEIGHT - 20),
        fontsize=30,
        color="white")

    if is_game_over:
        screen.draw.text("Game Over", 
            center=(WIDTH / 2, HEIGHT / 2 + 40), 
            fontsize=50, 
            color="red")    
        screen.draw.text("Final Score: " + str(score),
            center=(WIDTH / 2, HEIGHT / 2 + 90),
            fontsize=30,
            color="white")

     


def on_key_down(key):
    global frame, velocity, is_game_over, score

    #Keluar dari game
    if key == keys.ESCAPE:
        quit()

    if key == keys.SPACE and is_game_over:
        frame = 0
        velocity = 0
        score = 0
        bird.pos = (75, 250)
        bird.image = bird_images[0]
        reset_pipes()
        is_game_over = False