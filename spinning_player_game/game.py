import pygame
import math
pygame.init()


clock = pygame.time.Clock()
SCREEN_W , SCREEN_H = 1000,800

screen = pygame.display.set_mode((SCREEN_W,SCREEN_H))

cx = SCREEN_W/2
cy = SCREEN_H/2
circle_radius = 30
c_speed = 10

enemy_x = cx + 200
enemy_y = cy + 200
enemy_radius  = 20
enemy_speed = 5
enemy_hp = 5


player_x = cx + circle_radius + 50
player_y = cy + circle_radius + 50
prev_circle_y = cy
prev_circle_x = cx
player_radius = 15
running = True

#bullet 
bullets = []
bullets_to_remove = []
bullet_speed = 10 
bullet_shot = 0
count_t = 0
while running:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False
    if event.type ==pygame.KEYDOWN:
      if event.key  == pygame.K_SPACE:
        if bullet_shot < 3:
          m_pos = pygame.mouse.get_pos()
          bullet_dx =  m_pos[0] - player_x
          bullet_dy = m_pos[1] - player_y

          bullet_direction = pygame.Vector2(bullet_dx,bullet_dy)
          if bullet_direction.length() != 0:
            bullet_direction = bullet_direction.normalize()
          
          new_bullet = [pygame.Rect(player_x,player_y,5,5),bullet_direction]
          bullets.append(new_bullet)
          bullet_shot +=1
  
  

  for bullet in bullets:
    bullet[0].x += bullet[1].x *bullet_speed
    bullet[0].y += bullet[1].y*bullet_speed
    if bullet[0].x <= -10 or bullet[0].x >= SCREEN_W+10:
      bullets_to_remove.append(bullet)
    elif bullet[0].y >= SCREEN_H+10 or bullet[0].y <= -10:
      bullets_to_remove.append(bullet)
    
  if bullet_shot >=3:
    count_t +=1
    if count_t >= 120:
      bullet_shot = 0
      count_t = 0

  keys = pygame.key.get_pressed()
  if keys[pygame.K_UP] or keys[pygame.K_w]:
    cy -= c_speed
  if keys[pygame.K_DOWN] or keys[pygame.K_s]:
    cy += c_speed
  if keys[pygame.K_LEFT] or keys[pygame.K_a]:
    cx -= c_speed
  if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
    cx += c_speed

  if enemy_hp <= 0:
    enemy_hp = 5
    enemy_x = player_x + 300
    enemy_y = player_y + 300
  #enemy movement
  circle_velocity = pygame.Vector2(
    cx - prev_circle_x,
    cy - prev_circle_y
  )

  dx = cx - enemy_x
  dy = cy - enemy_y

  circle_direction = pygame.Vector2(dx,dy)
  if circle_direction.length() != 0:
    circle_direction = circle_direction.normalize()


  enemy_x += (circle_direction.x * enemy_speed)
  enemy_y += (circle_direction.y * enemy_speed)

  enemy_x = max(enemy_radius,min(enemy_x,SCREEN_W - enemy_radius))
  enemy_y = max(enemy_radius,min(SCREEN_H - enemy_radius,enemy_y))

  #player_movement
  mouse_pos = pygame.Vector2(pygame.mouse.get_pos())
  rad = math.radians(-1) 
  core_dx = mouse_pos.x - cx  
  core_dy = mouse_pos.y - cy
  direction = pygame.Vector2(core_dx,core_dy)
  if direction.length() != 0:
    direction = direction.normalize()
  else:
    direction = pygame.Vector2(1,0)
  
  
  edge_x = (direction.x * circle_radius) + cx 
  edge_y = (direction.y * circle_radius) + cy

  new_dx = edge_x - cx
  new_dy = edge_y - cy
  offset_x = new_dx * math.cos(rad) - new_dy * math.sin(rad)
  offset_y = new_dx * math.sin(rad) + new_dy * math.cos(rad)

  new_x = offset_x + cx
  new_y = offset_y + cy 
  player_x = new_x + (direction.x * 50)
  player_y = new_y  + (direction.y * 50)
  
  # player_x = max(player_radius,min(SCREEN_W - player_radius , player_x))
  # player_y = max(player_radius,min(SCREEN_H- player_radius , player_y))
  cx = max(circle_radius , min(cx , SCREEN_W - circle_radius))
  cy = max(circle_radius , min(cy , SCREEN_H - circle_radius))
  screen.fill("white")
  pygame.draw.circle(screen,"red",(cx,cy),circle_radius)
  pygame.draw.circle(screen,"blue",(player_x,player_y),player_radius)
  pygame.draw.circle(screen,"black",(enemy_x,enemy_y),enemy_radius)
  for bullet in bullets:
    pygame.draw.rect(screen,"red",bullet[0])
  prev_circle_x = cx
  prev_circle_y = cy

  
  for bullet in bullets:
    b = pygame.Vector2(bullet[0].centerx,bullet[0].centery)
    e = pygame.Vector2(enemy_x,enemy_y)
    if b.distance_to(e) <= enemy_radius + 5:
      enemy_hp -=1
      bullets_to_remove.append(bullet)
    
  
  for bullet in bullets_to_remove:
    bullets.remove(bullet)
  
  bullets_to_remove.clear()

  pygame.display.flip() 
  clock.tick(60)

pygame.quit()