import pygame
import random

pygame.init()

font = pygame.font.Font(None, 36)
small_font = pygame.font.Font(None, 16)


def textdraw(text, x, y, color):
    pic = small_font.render(text, False, color)
    pic = pygame.transform.scale(pic, (pic.get_width() * 3, pic.get_height() * 3))
    
    black_border = small_font.render(text, False, "black")
    black_border = pygame.transform.scale(black_border, (black_border.get_width() * 3, black_border.get_height() * 3))
    
    for dx, dy in [(-3, -3), (3, -3), (-3, 3), (3, 3)]:
        screen.blit(black_border, (x + dx, y + dy))

    screen.blit(pic, (x, y))

CELL_SIZE = 20
GRID = 30

screen = pygame.display.set_mode(((CELL_SIZE * GRID), (CELL_SIZE * GRID)))
clock = pygame.time.Clock()
title = pygame.display.set_caption("SNAKE")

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
CLASSIC_MODE_DELAY = 150
SPEED_MODE_DELAY = 200
MIN_DELAY = 70
DELAY_STEP = 5
last_move_time = 0

food = spawn_food(snake)

score = 0

current = "menu"

mode = "classic"

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT and direction != (1, 0):
                direction = (-1, 0)
            elif event.key == pygame.K_RIGHT and direction != (-1, 0):
                direction = (1, 0)
            elif event.key == pygame.K_UP and direction != (0, 1):
                direction = (0, -1)
            elif event.key == pygame.K_DOWN and direction != (0, -1):
                direction = (0, 1)
            elif event.key == pygame.K_r and current == "game_over":
                snake = [(10, 10), (10, 11), (10, 12)]
                direction = (0, -1)
                food = spawn_food(snake)
                current = "playing"
                score = 0
                if mode == "speed":
                    MOVE_DELAY = SPEED_MODE_DELAY
                else:
                    MOVE_DELAY = CLASSIC_MODE_DELAY

            if event.key == pygame.K_RETURN and current == "menu":
                current = "playing"
                if mode == "speed":
                    MOVE_DELAY = SPEED_MODE_DELAY
                    print(MOVE_DELAY)
                else:
                    MOVE_DELAY = CLASSIC_MODE_DELAY
                    print(MOVE_DELAY)

            if event.key == pygame.K_1 and current == "menu":
                mode = "classic"
                
            if event.key == pygame.K_2 and current == "menu":
                mode = "speed"

            if event.key == pygame.K_ESCAPE and current == "game_over":
                current = "menu"
                snake = [(10, 10), (10, 11), (10, 12)]
                direction = (0, -1)
                food = spawn_food(snake)
                score = 0

    now = pygame.time.get_ticks()
    if (now - last_move_time) >= MOVE_DELAY and current == "playing":
        new_head = (snake[0][0] + direction[0], snake[0][1] + direction[1])
        if (new_head[1] < 0) or (new_head[0] < 0) or (new_head[0] >= GRID) or (new_head[1] >= GRID) or (new_head in snake):
            current = "game_over"
            print("hit")
        else:
            snake.insert(0, new_head)
            last_move_time = now
            if (new_head == food):
                food = spawn_food(snake)
                score += 1
                if mode == "speed":
                    MOVE_DELAY = max(MIN_DELAY, SPEED_MODE_DELAY - (score * DELAY_STEP))
                    print(MOVE_DELAY)
            else:
                snake.pop()

    for row in range(GRID):
        for col in range(GRID):
            if ((col + row) % 2) == 0:
                color = (40, 40, 40)
            else:
                color = (55, 55, 55)
            pygame.draw.rect(screen, color, cell_to_rect(col,row))

    pygame.draw.rect(screen, "red", cell_to_rect(food[0], food[1]))

    for col, row in snake:
        pygame.draw.rect(screen, (170, 255, 0), (cell_to_rect(col,row)))

    head_col, head_row = snake[0]
    pygame.draw.rect(screen, "yellow", (cell_to_rect(head_col,head_row)))

    textdraw(f"Score : {score}", 10, 10, "white")

    if current == "game_over":
        gameOver_pic = font.render("GAME OVER!!", True, "red")
        KO_rect = gameOver_pic.get_rect(center=(((CELL_SIZE * GRID)/2), ((CELL_SIZE * GRID)/2)))
        screen.blit(gameOver_pic, KO_rect)

    if current == "menu":
        # for title
        title_pic = font.render("SNAKE", True, "white")
        title_rect = title_pic.get_rect(center=(((CELL_SIZE * GRID)/2), ((CELL_SIZE * GRID)/2) - 30))
        screen.blit(title_pic, title_rect)
        # for start
        start_pic = font.render("Press Enter to Start!", True, "white")
        start_rect = start_pic.get_rect(center=(((CELL_SIZE * GRID)/2), ((CELL_SIZE * GRID)/2) + 30))
        screen.blit(start_pic, start_rect)
        # for classic mode
        classic_mode_pic = font.render("Press 1 for Classic mode!", True, "white")
        classic_mode_rect = classic_mode_pic.get_rect(center=(((CELL_SIZE * GRID)/2), ((CELL_SIZE * GRID)/2) + 70))
        screen.blit(classic_mode_pic, classic_mode_rect)
        # for speed mode
        speed_mode_pic = font.render("Press 2 for Speed mode!", True, "white")
        speed_mode_rect = speed_mode_pic.get_rect(center=(((CELL_SIZE * GRID)/2), ((CELL_SIZE * GRID)/2) + 110))
        screen.blit(speed_mode_pic, speed_mode_rect)

    pygame.display.flip()

    clock.tick(60)

pygame.quit()