import pygame
import math
from random import randint
pygame.init()

clock = pygame.time.Clock()

SCREEN_W,SCREEN_H = 800,800

screen = pygame.display.set_mode((SCREEN_W,SCREEN_H))
distances = []

#player
player_pos = pygame.Vector2(SCREEN_W//2 , SCREEN_H//2)
player_vel = 5
player_radius = 30
player_angle = math.radians(0)
rotation_speed = math.radians(0.5)
FOV = math.radians(60)
no_of_ray = 7
step_angle = FOV / no_of_ray
max_distance = [float("-inf"),(0,0)]
#walls
walls = []
for x in range(10):
  random_pos_x = randint(0,SCREEN_W - 30)
  random_pos_y = randint(0,SCREEN_H-60)
  walls.append(pygame.Rect(random_pos_x,random_pos_y,30,60))



#game loop
running = True
while running:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False
  

  if len(distances) != 0:
    diff_angle = max_distance[2] - player_angle
    player_angle += diff_angle*0.5
    player_pos += max_distance[1]*player_vel
  distances = []
  max_distance = [float("-inf"),(0,0)]
  #ket handeling
  keys = pygame.key.get_pressed()
  if keys[pygame.K_w]:
    player_pos.y -= player_vel
  if keys[pygame.K_s]:
    player_pos.y += player_vel
  if keys[pygame.K_a]:
    player_pos.x -= player_vel
  if keys[pygame.K_d]:
    player_pos.x += player_vel
  if keys[pygame.K_e]:
    player_angle += rotation_speed
  if keys[pygame.K_q]:
    player_angle -= rotation_speed
  
  player_pos.x = max(player_radius , min(SCREEN_W - player_radius,player_pos.x))
  player_pos.y = max(player_radius, min(SCREEN_H - player_radius, player_pos.y))
  for wall in walls:
    if player_pos.distance_to(pygame.Vector2(wall.centerx,wall.centery)) <=   player_radius + max(wall.width, wall.height)/2:
      push_dir = player_pos - wall.center
      if push_dir.length() > 0:
          push_dir = push_dir.normalize()
      player_pos += push_dir * 5
  screen.fill("black")
  for wall in walls:
    pygame.draw.rect(screen , "white", wall)
  pygame.draw.circle(screen , "white", player_pos , player_radius)
  for i in range(no_of_ray):
    ray_angle = player_angle - FOV / 2 + i* step_angle
    direction = pygame.Vector2(math.cos(ray_angle), math.sin(ray_angle))
    ray_end = player_pos + direction * 1000
    for wall in walls:
      clip_line = wall.clipline(player_pos.x , player_pos.y , ray_end[0] , ray_end[1])
      if clip_line:
        ray_end = clip_line[0]
    distance = player_pos.distance_to(ray_end)
    distances.append([distance,direction,ray_angle])
    if distance > max_distance[0]:
      max_distance = [distance,direction,ray_angle]
    pygame.draw.line(screen , "yellow", player_pos, ray_end)
  pygame.display.update()
  clock.tick(60)

pygame.quit()

