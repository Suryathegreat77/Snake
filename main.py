import pygame
import random
import json
import sys
import os

pygame.init()

font = pygame.font.Font(None, 16)


def textdraw(text, x, y, color, alpha=255, scale=3):
    pic = font.render(text, False, color)
    pic = pygame.transform.scale(pic, (pic.get_width() * scale, pic.get_height() * scale))
    pic.set_alpha(alpha)
    rect = pic.get_rect(center=(x, y))
    
    black_border = font.render(text, False, "black")
    black_border = pygame.transform.scale(black_border, (black_border.get_width() * scale, black_border.get_height() * scale))
    black_border.set_alpha(alpha)
    
    for dx in (-scale, 0, scale):
        for dy in (-scale, 0, scale):
            screen.blit(black_border, (rect.x + dx, rect.y + dy))

    screen.blit(pic, rect)

CELL_SIZE = 20
GRID = 25

screen = pygame.display.set_mode(((CELL_SIZE * GRID), (CELL_SIZE * GRID)))
clock = pygame.time.Clock()
title = pygame.display.set_caption("SNAKE")

def resource_path(relative):
    base = getattr(sys, "_MEIPASS", os.path.abspath("."))
    return os.path.join(base, relative)

body_img = pygame.image.load(resource_path("images/snake_body.png")).convert_alpha()
body_left = pygame.transform.rotate(body_img, 90)
body_down = pygame.transform.rotate(body_img, 180)
body_right = pygame.transform.rotate(body_img, 270)

body = {(0, -1) : body_img,
        (-1, 0) : body_left,
        (0, 1) : body_down,
        (1, 0) : body_right
}

head_img = pygame.image.load(resource_path("images/snake_head.png")).convert_alpha()
head_left = pygame.transform.rotate(head_img, 90)
head_down = pygame.transform.rotate(head_img, 180)
head_right = pygame.transform.rotate(head_img, 270)

head = {(0, -1) : head_img,
        (-1, 0) : head_left,
        (0, 1) : head_down,
        (1, 0) : head_right
}

food_img = pygame.image.load(resource_path("images/food.png")).convert_alpha()

running = True

def cell_to_rect(col, row):
    my_rect = pygame.Rect((col*CELL_SIZE), (row*CELL_SIZE), CELL_SIZE, CELL_SIZE)
    return my_rect

def spawn_food(snake):
    food_col = random.randint(0, (GRID -1))
    food_row = random.randint(0, (GRID -1))
    food = (food_col, food_row)
    while food in snake:
        food_col = random.randint(0, (GRID -1))
        food_row = random.randint(0, (GRID -1))
        food = (food_col, food_row)
    return food

snake = [(10, 10), (10, 11), (10, 12)]
direction = (0, -1)

MOVE_DELAY = 100
CLASSIC_MODE_DELAY = 120
SPEED_MODE_DELAY = 200
MIN_DELAY = 60
DELAY_STEP = 5
last_move_time = 0

food = spawn_food(snake)

score = 0

current = "menu"

mode = "classic"

overlay = pygame.Surface((CELL_SIZE * GRID, CELL_SIZE * GRID), pygame.SRCALPHA)
overlay.fill((20, 30, 40, 110))

if getattr(sys, "frozen", False):
    base = os.path.dirname(sys.executable)
else:
    base = os.path.dirname(os.path.abspath(__file__))

SCORE_FILE = os.path.join(base, "highscore.json") 

high_score = {"classic" : 0, "speed" : 0}
try:
    with open(SCORE_FILE) as f:
        high_score = json.load(f)
except FileNotFoundError:
    pass

eat_sound = pygame.mixer.Sound(resource_path("sounds/eat.wav"))

game_over_sound = pygame.mixer.Sound(resource_path("sounds/game_over_sound.wav"))

pygame.mixer.music.load(resource_path("sounds/bg_music.wav"))
pygame.mixer.music.set_volume(0.2)
pygame.mixer.music.play(-1)

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT and direction != (1, 0) and current == "playing":
                direction = (-1, 0)
            elif event.key == pygame.K_RIGHT and direction != (-1, 0) and current == "playing":
                direction = (1, 0)
            elif event.key == pygame.K_UP and direction != (0, 1) and current == "playing":
                direction = (0, -1)
            elif event.key == pygame.K_DOWN and direction != (0, -1) and current == "playing":
                direction = (0, 1)
            elif event.key == pygame.K_r and (current == "game_over" or current == "paused"):
                snake = [(10, 10), (10, 11), (10, 12)]
                direction = (0, -1)
                food = spawn_food(snake)
                current = "playing"
                score = 0
                if mode == "speed":
                    MOVE_DELAY = SPEED_MODE_DELAY
                else:
                    MOVE_DELAY = CLASSIC_MODE_DELAY

            if event.key == pygame.K_1 and current == "menu":
                mode = "classic"
                current = "playing"
                MOVE_DELAY = CLASSIC_MODE_DELAY
                
            if event.key == pygame.K_2 and current == "menu":
                mode = "speed"
                current = "playing"
                MOVE_DELAY = SPEED_MODE_DELAY

            if event.key == pygame.K_ESCAPE and (current == "game_over" or current == "paused"):
                current = "menu"
                snake = [(10, 10), (10, 11), (10, 12)]
                direction = (0, -1)
                food = spawn_food(snake)
                score = 0

            if event.key == pygame.K_p:
                if current == "playing":
                    current = "paused"
                elif current == "paused":
                    current = "playing"
                    last_move_time = pygame.time.get_ticks()

    now = pygame.time.get_ticks()
    if (now - last_move_time) >= MOVE_DELAY and current == "playing":
        new_head = (snake[0][0] + direction[0], snake[0][1] + direction[1])
        if (new_head[1] < 0) or (new_head[0] < 0) or (new_head[0] >= GRID) or (new_head[1] >= GRID) or (new_head in snake):
            current = "game_over"
            game_over_sound.play()
            if (score > high_score[mode]):
                high_score[mode] = score
                with open(SCORE_FILE, "w") as f:
                    json.dump(high_score, f)
        else:
            snake.insert(0, new_head)
            last_move_time = now
            if (new_head == food):
                food = spawn_food(snake)
                score += 1
                eat_sound.play()
                if mode == "speed":
                    MOVE_DELAY = max(MIN_DELAY, SPEED_MODE_DELAY - (score * DELAY_STEP))
            else:
                snake.pop()

    for row in range(GRID):
        for col in range(GRID):
            if ((col + row) % 2) == 0:
                color = (170, 215, 81)
            else:
                color = (162, 209, 73)
            pygame.draw.rect(screen, color, cell_to_rect(col,row))

    screen.blit(food_img, cell_to_rect(food[0], food[1]))

    for col, row in snake[1:]:
        screen.blit(body[direction], cell_to_rect(col, row))

    head_col, head_row = snake[0]
    screen.blit(head[direction], cell_to_rect(head_col, head_row))

    textdraw(f"Score : {score}", 90, 25, "white", 190)

    if current == "game_over":
        screen.blit(overlay, (0, 0))
        textdraw("GAME OVER !", ((CELL_SIZE * GRID)/2), (((CELL_SIZE * GRID)/2) - 150), "red", scale= 6)
        textdraw("Press ESC To Return !", ((CELL_SIZE * GRID)/2), (((CELL_SIZE * GRID)/2) - 50), "white")
        textdraw("Press R to Retry !", ((CELL_SIZE * GRID)/2), ((CELL_SIZE * GRID)/2), "white")
        textdraw(f"Score : {score}", ((CELL_SIZE * GRID)/2), (((CELL_SIZE * GRID)/2) + 100), "white")
        textdraw(f"Best : {high_score[mode]}", ((CELL_SIZE * GRID)/2), (((CELL_SIZE * GRID)/2) + 150), "white")    

    if current == "menu":
        screen.blit(overlay, (0, 0))
        # for title
        textdraw("SNAKE", (CELL_SIZE * GRID)/2, (((CELL_SIZE * GRID)/2) - 110), "lightyellow", scale= 6)
        # for classic mode
        textdraw("1 - Classic Mode!", (CELL_SIZE * GRID)/2, ((CELL_SIZE * GRID)/2), "lightyellow", scale = 4)
        # for speed mode
        textdraw("2 - Speed Mode!", ((CELL_SIZE * GRID)/2), (((CELL_SIZE * GRID)/2) + 60), "lightyellow", scale = 4)

    if current == "paused":
        screen.blit(overlay, (0,0))
        textdraw("PAUSED !", ((CELL_SIZE * GRID)/2), (((CELL_SIZE * GRID)/2) - 150), "lightblue", scale=6)
        textdraw("Press P To Resume", ((CELL_SIZE * GRID)/2), ((CELL_SIZE * GRID)/2), "white")
        textdraw("Press ESC To Return !", ((CELL_SIZE * GRID)/2), (((CELL_SIZE * GRID)/2) + 50), "white")
        textdraw("R - Retry !", ((CELL_SIZE * GRID)/2), (((CELL_SIZE * GRID)/2) + 100), "white")

    pygame.display.flip()

    clock.tick(60)

pygame.quit()