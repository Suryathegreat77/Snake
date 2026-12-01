import pygame

pygame.init()

screen = pygame.display.set_mode((600, 600))
clock = pygame.time.Clock()
title = pygame.display.set_caption("SNAKE")

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill("darkgrey")

    pygame.display.flip()

    clock.tick(60)

pygame.quit()