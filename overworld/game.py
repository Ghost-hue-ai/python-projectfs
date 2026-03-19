import pygame
pygame.init()


clock =pygame.time.Clock()

SCREEN_W , SCREEN_H = 600,600

screen  = pygame.display.set_mode((SCREEN_W,SCREEN_H))

camera_x = 0
camera_y = 0

GRID_SIZE = 50
CAMERA_SPEED =10

running = True
while running:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False


  keys = pygame.key.get_pressed()
  if keys[pygame.K_a]:
        camera_x -= CAMERA_SPEED
  if keys[pygame.K_d]:
        camera_x += CAMERA_SPEED
  if keys[pygame.K_w]:
        camera_y -= CAMERA_SPEED
  if keys[pygame.K_s]:
        camera_y += CAMERA_SPEED
  start_x = camera_x // GRID_SIZE *GRID_SIZE
  start_y = camera_y // GRID_SIZE *GRID_SIZE


  screen.fill((30,30,30))
  for x in range(start_x,start_x +SCREEN_H+GRID_SIZE , GRID_SIZE):
    screen_x = x - camera_x
    pygame.draw.line(screen,(80,80,80),(screen_x,0),(screen_x,SCREEN_H))
  
  for y in range(start_y, start_y +SCREEN_W + GRID_SIZE , GRID_SIZE):
    screen_y = y - camera_y
    pygame.draw.line(screen,(80,80,80),(0,screen_y),(SCREEN_W,screen_y))
  pygame.display.flip()

  clock.tick(60)

pygame.quit()