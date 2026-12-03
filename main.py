import pygame
import random

pygame.init()

font = pygame.font.Font(None, 36)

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
last_move_time = 0

food = spawn_food(snake)

game_over = False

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
            elif event.key == pygame.K_r and game_over:
                snake = [(10, 10), (10, 11), (10, 12)]
                direction = (0, -1)
                food = spawn_food(snake)
                game_over = False
                score = 0

            if event.key == pygame.K_RETURN and current == "menu":
                current = "playing"
            if event.key == pygame.K_1 and current == "menu":
                mode == "classic"
                print(mode)
            if event.key == pygame.K_2:
                mode = "speed"
                print(mode)


    now = pygame.time.get_ticks()
    if (now - last_move_time) >= MOVE_DELAY and not game_over and current == "playing":
        new_head = (snake[0][0] + direction[0], snake[0][1] + direction[1])
        if (new_head[1] < 0) or (new_head[0] < 0) or (new_head[0] >= GRID) or (new_head[1] >= GRID) or (new_head in snake):
            game_over = True 
            print("hit")
        else:
            snake.insert(0, new_head)
            last_move_time = now
            if (new_head == food):
                food = spawn_food(snake)
                score += 1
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

    score_pic = font.render(f"Score : {score}", True, "white")
    screen.blit(score_pic, (10,10))

    if game_over == True:
        gameOver_pic = font.render("GAME OVER!!", True, "red")
        KO_rect = gameOver_pic.get_rect(center=(((CELL_SIZE * GRID)/2), ((CELL_SIZE * GRID)/2)))
        screen.blit(gameOver_pic, KO_rect)

    if current == "menu":
        title_pic = font.render("SNAKE", True, "white")
        title_rect = title_pic.get_rect(center=(((CELL_SIZE * GRID)/2), ((CELL_SIZE * GRID)/2) - 30))
        screen.blit(title_pic, title_rect)
        start_pic = font.render("Press Enter to start", True, "white")
        start_rect = start_pic.get_rect(center=(((CELL_SIZE * GRID)/2), ((CELL_SIZE * GRID)/2) + 30))
        screen.blit(start_pic, start_rect)

    pygame.display.flip()

    clock.tick(60)

pygame.quit()