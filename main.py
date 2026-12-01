import pygame

pygame.init()

CELL_SIZE = 20
GRID = 30

screen = pygame.display.set_mode(((CELL_SIZE * GRID), (CELL_SIZE * GRID)))
clock = pygame.time.Clock()
title = pygame.display.set_caption("SNAKE")

running = True

def cell_to_rect(col, row):
    my_rect = pygame.Rect((col*CELL_SIZE), (row*CELL_SIZE), CELL_SIZE, CELL_SIZE)
    return my_rect

snake = [(10, 10), (10, 11), (10, 12)]

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    for row in range(GRID):
        for col in range(GRID):
            if ((col + row) % 2) == 0:
                color = (40, 40, 40)
            else:
                color = (55, 55, 55)
            pygame.draw.rect(screen, color, cell_to_rect(col,row))

    for col, row in snake:
        pygame.draw.rect(screen, (170, 255, 0), (cell_to_rect(col,row)))
        pygame.draw.rect(screen, "yellow", (cell_to_rect(10,10)))

    pygame.display.flip()

    clock.tick(60)

pygame.quit()