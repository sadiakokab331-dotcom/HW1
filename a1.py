import pygame

pygame.init()

window = pygame.display.set_mode((400, 400))

window.fill((255, 255, 255))

GREEN = (0, 255, 0)

pygame.draw.circle(window, GREEN, (200, 200), 50)

pygame.draw.rect(window, (0, 125, 255), pygame.Rect(30, 30, 60, 60))

pygame.display.flip()

running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            running = False
pygame.quit()