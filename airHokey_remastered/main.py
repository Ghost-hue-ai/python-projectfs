import pygame
pygame.init()

clock = pygame.time.Clock()

SCREEN_W,SCREEN_H = 500,500
FPS = 60
screen = pygame.display.set_mode((SCREEN_W,SCREEN_H))

#ball
ball_x = SCREEN_W/2
ball_y = SCREEN_H/2
ball_radius = 25
dragging = False
mouse_x_offset= 0
mouse_y_offset= 0
ball_vel = pygame.Vector2(0,0)

#player
player_x = SCREEN_W/2
player_y = SCREEN_H-20
player_radius = 30
prev_player_x = 0
prev_player_y = 0


#enemy
enemy_x = SCREEN_W/2
enemy_y = 20
enemy_radius = 30
enemy_vel = 8
prev_enemy_x = 0
prev_enemy_y = 0

#boundary
top_boundary = player_radius
bottom_boundary = SCREEN_H - player_radius
left_boundary = player_radius
right_boundary = SCREEN_W - player_radius

running = True
while running:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False
    if event.type == pygame.MOUSEBUTTONDOWN:
      
      m_pos = pygame.Vector2(pygame.mouse.get_pos())
      player_vec = pygame.Vector2(player_x,player_y)
      if m_pos.distance_to(player_vec) <= player_radius:
        dragging = True
        mouse_x_offset = player_x - m_pos[0]
        mouse_y_offset = player_y - m_pos[1]
    elif event.type == pygame.MOUSEBUTTONUP:
      dragging = False
    

  if dragging:
    mouse_pos = pygame.mouse.get_pos()
    player_x  = mouse_pos[0] + mouse_x_offset
    player_y = mouse_pos[1] + mouse_y_offset

  

  if ball_y <= top_boundary:
    ball_vel.y *= -1
  if ball_y >= bottom_boundary:
    ball_vel.y *= -1
  if ball_x <= left_boundary:
    ball_vel.x*= -1
  if ball_x >= right_boundary:
    ball_vel.x *= -1 
  

  player_x = max(player_radius,min(SCREEN_W - player_radius , player_x))
  # player_y = max(SCREEN_W/2 + player_radius, min(SCREEN_H - player_radius, player_y))

  if ball_vel.length() !=0:
    ball_direction = ball_vel.normalize()
    ball_x += ball_vel.x
    ball_y += ball_vel.y
    ball_vel *= 0.9

  

  ball_x = max(ball_radius, min(SCREEN_W - ball_radius, ball_x))
  ball_y = max(ball_radius,min(SCREEN_H - ball_radius , ball_y))
    
  player_vel = pygame.Vector2(
    player_x - prev_player_x,
    player_y - prev_player_y
  )
  if pygame.Vector2(ball_x,ball_y).distance_to(pygame.Vector2(player_x,player_y)) <= player_radius + ball_radius:
    dx = ball_x - player_x
    dy = ball_y - player_y
    direction = pygame.Vector2(dx,dy)
    if direction.length() != 0:
      direction = direction.normalize()

    ball_vel = direction * player_vel.length() * 1.5
    
  


  #for enemy movement
  
  R_direction = pygame.Vector2(ball_x-enemy_x, ball_y - enemy_y).normalize()
  enemy_x += R_direction.x * enemy_vel
  enemy_y += R_direction.y * enemy_vel 
  distance = pygame.Vector2(ball_x, ball_y).distance_to(pygame.Vector2(enemy_x,enemy_y))
  if distance <= enemy_radius + ball_radius:
    e_dx = ball_x - enemy_x
    e_dy = ball_y - enemy_y
    overlap = (enemy_radius + ball_radius) - distance
    e_direction = pygame.Vector2(e_dx,e_dy)
    if e_direction.length()!=0:
      e_direction = e_direction.normalize()
      ball_x += e_direction.x * overlap
      ball_y += e_direction.y * overlap
      ball_vel = e_direction * enemy_vel 
     
  
  enemy_x = max(enemy_radius,min(SCREEN_W,enemy_x))
  enemy_y = max(player_radius,min(SCREEN_H/2 - enemy_radius,enemy_y))

  screen.fill("black")
  pygame.draw.line(screen,"white",(0,SCREEN_H/2),(SCREEN_W,SCREEN_H/2))
  pygame.draw.circle(screen,"white",(SCREEN_W/2,SCREEN_H/2),20,4)
  pygame.draw.circle(screen,"blue",(ball_x,ball_y),ball_radius)
  pygame.draw.circle(screen,"white",(player_x,player_y),player_radius)
  pygame.draw.circle(screen,"red",(enemy_x,enemy_y),enemy_radius)


  #setting prev player vel
  prev_player_x = player_x
  prev_player_y = player_y

  prev_enemy_x = enemy_x
  prev_enemy_y = enemy_y

  pygame.display.flip()
  clock.tick(FPS)

pygame.quit()