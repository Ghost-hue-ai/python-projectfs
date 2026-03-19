import pygame
import math
pygame.init()

clock = pygame.time.Clock()

SCREEN_W,SCREEN_H = 800 ,800
screen = pygame.display.set_mode((SCREEN_W,SCREEN_H))
player_pos = pygame.Vector2(SCREEN_W//2 - 100,SCREEN_H//2+100)
player_radius = 30
player_speed =10

wall_pos = pygame.Vector2(SCREEN_W//2,SCREEN_H//2)
wall = pygame.Rect(SCREEN_W//2,SCREEN_H//2,30,40)

##ray
start = player_pos
player_angle = 0
line_max_val = 300
FOV = math.radians(30)
n_of_rays = 60
step_angle = FOV/n_of_rays


running = True
while running:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False


  direction = pygame.Vector2(
    math.cos(player_angle),
    math.sin(player_angle)
  )


  keys = pygame.key.get_pressed()

  

  rotation_speed = 0.1
  if keys[pygame.K_w]:
    player_pos.y -= player_speed
  if keys[pygame.K_s]:
    player_pos.y += player_speed
  if keys[pygame.K_a]:
    player_pos.x -= player_speed
  if keys[pygame.K_d]:
    player_pos.x += player_speed
  if keys[pygame.K_q]:
    player_angle -= rotation_speed
  if keys[pygame.K_e]:
    player_angle += rotation_speed
  screen.fill("black")
  pygame.draw.rect(screen,"white",wall)
  pygame.draw.circle(screen,"white",player_pos,player_radius)
  for i in range(n_of_rays):
    ray_angle = player_angle - FOV/2 + i * step_angle
    direction = pygame.Vector2(math.cos(ray_angle), math.sin(ray_angle))

    ray_end = player_pos + direction * line_max_val
    clip_line = wall.clipline(player_pos.x, player_pos.y , ray_end.x , ray_end.y)
    if clip_line:
      ray_end = clip_line[0]
    pygame.draw.line(screen , "yellow", player_pos, ray_end, 3)


  pygame.display.update()
  clock.tick(60)

pygame.quit()