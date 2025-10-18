import pygame
from pygame.locals import *
import time
WIDTH = 600
HEIGHT = 600
TITLE = "falling cat"
pygame.init()
canvas = pygame.display.set_mode([WIDTH, HEIGHT])
pygame.display.set_caption(TITLE)
bg = pygame.transform.scale(pygame.image.load("space.png"), (WIDTH,HEIGHT*2))
cat = pygame.image.load("cat.png")
cat = pygame.transform.scale(cat, (50, 50))
dog = pygame.image.load("images\dog.png")
dog = pygame.transform.scale(dog, (67,67))
dogx, dogy = WIDTH / 3, 50
catx, caty = WIDTH / 2, 50
bgx, bgy = 0,0

while dogy < HEIGHT and caty < HEIGHT:
    canvas.blit(bg, (0, bgy))
    canvas.blit(dog, (dogx, dogy))
    canvas.blit(cat, (catx, caty))
    pygame.display.flip()
    bgy -= 10
    if bgy < -HEIGHT:
        bgy = 0
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            exit(0)
        if e.type == pygame.KEYDOWN:
            if e.key == K_w and dogy > 0:
                dogy -= 10
            elif e.key == K_s and dogy < HEIGHT  - 50:
                dogy += 10
            elif e.key == K_a and dogx < WIDTH - 50:
                dogx += 10
            elif e.key == K_RIGHT and dogx > 0:
                dogx -= 10
            if e.key == K_UP and caty > 0:
                caty -= 10
            elif e.key == K_DOWN and caty < HEIGHT  - 50:
                caty += 10
            elif e.key == K_RIGHT and catx < WIDTH - 50:
                catx += 10
            elif e.key == K_LEFT and catx > 0:
                catx -= 10
    caty += 2
    dogy += 2
    time.sleep(0.05)
print("gameover")
    
