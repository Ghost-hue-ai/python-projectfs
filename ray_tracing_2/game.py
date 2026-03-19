import pygame
import math
clock = pygame.time.Clock()

SCREEN_W,SCREEN_H = 500,500

screen = pygame.display.set_mode((SCREEN_W,SCREEN_H))


#wall
wall = pygame.Rect(SCREEN_W//2 , SCREEN_H //2 , 30 , 50)

#player
player_pos = pygame.Vector2(SCREEN_W//2  - 100 ,  SCREEN_H//2)
player_vel = 8
player_radius = 30
player_angle = 0
rotation_speed =math.radians(1)

FOV = math.radians(30)
no_of_rays = 60
step_angle = FOV/(no_of_rays -1 )

running = True
while running:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False
  

  keys = pygame.key.get_pressed()
  if keys[pygame.K_w]:
    player_pos.y -= player_vel
  if keys[pygame.K_s]:
    player_pos.y += player_vel
  if keys[pygame.K_a]:
    player_pos.x -= player_vel
  if keys[pygame.K_d]:
    player_pos.x += player_vel
  if keys[pygame.K_q]:
    player_angle += rotation_speed
  if keys[pygame.K_e]:
    player_angle -= rotation_speed
  
  



  
  
  
  

  #clamping
  player_pos.x = max(player_radius, min(SCREEN_W - player_radius , player_pos.x))
  player_pos.y = max(player_radius,min(SCREEN_H - player_radius, player_pos.y))
  
  screen.fill("black")
  pygame.draw.rect(screen , "white" , wall)
  pygame.draw.circle(screen , "white",player_pos, player_radius)
  for i in range(no_of_rays):
    ray_angle = player_angle - FOV /2 + i * step_angle
    direction = pygame.Vector2(math.cos(ray_angle), math.sin(ray_angle))
    ray_end = player_pos + direction * SCREEN_W
    clip_end = wall.clipline(int(player_pos.x) , int(player_pos.y) , int(ray_end.x) , int(ray_end.y))
    if clip_end:
      ray_end = clip_end[0]
      distance = player_pos.distance_to(ray_end)
      distance *= math.cos(ray_angle - player_angle)
      slice_width = SCREEN_W // no_of_rays
      x_pos = i * slice_width

      wall_height = 2000/distance
      y_pos = SCREEN_H//2 - wall_height // 2
      pygame.draw.rect(screen , "blue", pygame.Rect(x_pos,y_pos,slice_width,wall_height))
    pygame.draw.line(screen,"yellow",player_pos,ray_end,1)
  pygame.display.update()
  clock.tick(60)

pygame.quit()