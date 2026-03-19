import pygame

pygame.init()

clock = pygame.time.Clock()


SCREEN_W , SCREEN_H = 500,500
screen = pygame.display.set_mode((SCREEN_W,SCREEN_H))



running = True


while running :
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False
  
  
  screen.fill("white")
  pygame.display.update()


pygame.quit()
