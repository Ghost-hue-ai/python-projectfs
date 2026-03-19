import pygame
pygame.init()

clock  = pygame.time.Clock()


SCREEN_H = 600
SCREEN_W = 800

screen  = pygame.display.set_mode((SCREEN_W,SCREEN_H))


running = True
#player
player_x = SCREEN_W/2
player_y = SCREEN_H/2
prev_player_x = player_x
prev_player_y = player_y
player_speed = 600
player_radius = 20
lead_amount = 0.5
#enemy
enemy_x = SCREEN_W/2  - 200
enemy_y = SCREEN_H/2 -200
enemy_radius = 15
enemy_speed = 400
while running:
  dt = clock.tick(60) / 1000
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False

  keys = pygame.key.get_pressed()
  if keys[pygame.K_w] or keys[pygame.K_UP]:
    player_y -= player_speed *dt
  if keys[pygame.K_s] or keys[pygame.K_DOWN]:
    player_y += player_speed *dt
  if keys[pygame.K_a] or keys[pygame.K_LEFT]:
    player_x -= player_speed *dt
  if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
    player_x += player_speed *dt
 
  
  enemy_pos = pygame.Vector2(enemy_x,enemy_y)
  player_pos = pygame.Vector2(player_x,player_y)
  player_velocity = pygame.Vector2(
    player_x - prev_player_x ,
    player_y - prev_player_y
    ) / dt

  distance_to_player = enemy_pos.distance_to(player_pos)
  t = distance_to_player / (enemy_speed)
  

  predicted_pos = pygame.Vector2(
    player_x + player_velocity.x * t,
    player_y + player_velocity.y * t
  )
  final_pos = player_pos.lerp(predicted_pos,lead_amount)
  dx = final_pos.x - enemy_pos.x
  dy = final_pos.y - enemy_pos.y
  direction = pygame.Vector2(dx,dy)
  if direction.length()!= 0:
    direction = direction.normalize()
  
  enemy_x += direction.x * enemy_speed *dt
  enemy_y += direction.y * enemy_speed *dt
  #clamping
  player_x = max(player_radius,min(SCREEN_W - player_radius, player_x))
  player_y = max(player_radius,min(SCREEN_H - player_radius,player_y))
  
  screen.fill("white")
  #drawing
  pygame.draw.circle(screen,"black",(player_x,player_y),player_radius)
  pygame.draw.circle(screen,"red",(enemy_x,enemy_y),enemy_radius)
  prev_player_x = player_x
  prev_player_y = player_y
  pygame.display.flip()
  

pygame.quit()