import pygame
from random import randint
pygame.init()
clock = pygame.time.Clock()


SCREEN_H = 400
SCREEN_W = 800
FPS = 60

screen = pygame.display.set_mode((SCREEN_W,SCREEN_H))


#surfaces
ground = pygame.Rect(0,250,SCREEN_W,300)
sky = pygame.Rect(0,0,SCREEN_W,300)

#player
player = pygame.Rect(50,0,20,50)
player.bottom = ground.top
jump_power = -10
gravity = 0.5
player_y_velocity = 0

#enemy
ground_enemy = pygame.Rect(SCREEN_W,0,30,20)
ground_enemy.bottom = ground.top
sky_enemy = pygame.Rect(SCREEN_W + 200 , 150, 30,10)
enemys = [ground_enemy,sky_enemy]
enemy_speed = 5
running = True
difficulty_timer = 0

while running:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False
    if event.type == pygame.KEYDOWN:
      if event.key == pygame.K_SPACE and player.bottom >= ground.top:
        player_y_velocity = jump_power

  difficulty_timer += 1
  if difficulty_timer % (FPS * 2) == 0:
    enemy_speed += 0.5
    difficulty_timer = 0
  player_y_velocity += gravity
  player.y += player_y_velocity

  for enemy in enemys:
    enemy.x -= min(enemy_speed,12)
    if enemy.x <= -100:
      enemy.x = randint(SCREEN_W,SCREEN_W+500)
    
  if player.bottom >= ground.top: 
    player_y_velocity = 0
    player.bottom = ground.top
  screen.fill("white")
  pygame.draw.rect(screen,"cyan",sky)
  pygame.draw.rect(screen,"green",ground)
  for enemy in enemys:
    pygame.draw.rect(screen,"brown",enemy)
  pygame.draw.rect(screen,"red",player)


  

  if player.colliderect(ground_enemy) or player.colliderect(sky_enemy):
    running = False

  pygame.display.flip()
  clock.tick(FPS)

pygame.quit()