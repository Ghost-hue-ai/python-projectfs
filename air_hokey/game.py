import pygame
import pygame.gfxdraw

pygame.init()
clock = pygame.time.Clock()

#SCREEN
SCREEN_WIDTH = 500
SCREEN_HEIGHT = 800
CENTERX = SCREEN_WIDTH /2
CENTERY = SCREEN_HEIGHT /2
screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))

##boundaries
top_boundary = 0
left_boundary = 0
bottom_boundary = SCREEN_HEIGHT
right_boundary = SCREEN_WIDTH


#enemy
enemy_x = CENTERX
enemy_y = 50
enemy_radius = 40
enemy_speed = 10

#player
player_x = CENTERX
player_y = SCREEN_HEIGHT - 50 
player_radius = 40
dragging = False


##Surfaces
#enemy_side_post
enemy_post = pygame.Rect(0,0,250,250)
enemy_post.center = (CENTERX,0)
enemy_speed = 5

#player_side_post
player_post = pygame.Rect(0,0,250,250)
player_post.center = (CENTERX,SCREEN_HEIGHT)

#ball
ball_x = CENTERX
ball_y = CENTERY
ball_radius = 30
ball_velocity = pygame.Vector2(0,0)
friction = 0.98
ball_moving = False
ball_velocity_x = 0
ball_velocity_y = 0
max_velocity = 15

#state variables
running = True
prev_player_x = player_x
prev_player_y = player_y
prev_enemy_x = enemy_x
prev_enemy_y = enemy_y

while running:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False

  
  # move ball
  ball_x += min(ball_velocity.x,max_velocity)
  ball_y += min(ball_velocity.y,max_velocity)
  ball_velocity *= friction

  predicted_ball_position = pygame.Vector2(ball_x,ball_y) + ball_velocity *10

  dx = enemy_x - ball_x
  dy = enemy_y - ball_y

  enemy_direction = predicted_ball_position - pygame.Vector2(enemy_x, enemy_y)
  if enemy_direction.length() != 0:
      enemy_direction = enemy_direction.normalize()

    # pixels per frame
  
  if ball_moving:
    enemy_x += enemy_direction.x * enemy_speed
    enemy_y += enemy_direction.y * enemy_speed

  

  if ball_velocity.length() < 0.05:
    ball_velocity = pygame.Vector2(0, 0)

  if ball_y-ball_radius <= top_boundary:
    ball_velocity.y *=-1
    ball_y = top_boundary+ball_radius
  if ball_y + ball_radius >= bottom_boundary:
    ball_velocity.y *= -1
    ball_y = bottom_boundary - ball_radius
  if ball_x + ball_radius >= right_boundary:
    ball_velocity.x *= -1
    ball_x = right_boundary - ball_radius
  if ball_x - ball_radius <= left_boundary:
    ball_velocity.x *=-1
    ball_x = left_boundary + ball_radius
  
  if dragging:
    mouse_pos = pygame.mouse.get_pos()
    player_x = mouse_pos[0]+offset_x
    player_y = mouse_pos[1]+offset_y
  
  

  player_x = max(player_radius, min(SCREEN_WIDTH - player_radius, player_x))
  player_y = max(CENTERY+player_radius, min(SCREEN_HEIGHT -player_radius, player_y))
  enemy_x = max(enemy_radius,min(SCREEN_WIDTH-enemy_radius,enemy_x))
  enemy_y = max(enemy_radius, min(SCREEN_HEIGHT/2 - enemy_radius, enemy_y))


  screen.fill("black")
  pygame.draw.line(screen,"white",(0,CENTERY),(SCREEN_WIDTH,CENTERY),3)
  pygame.draw.circle(screen,"white",(CENTERX,CENTERY),100,3)
  pygame.draw.rect(screen,"white",player_post,3)
  pygame.draw.rect(screen,"white",enemy_post,3)
  ball = pygame.draw.circle(screen,"white",(ball_x,ball_y),ball_radius,20)

  player = pygame.draw.circle(screen,"white",(player_x,player_y),player_radius)
  enemy = pygame.draw.circle(screen,"white",(enemy_x,enemy_y),enemy_radius)
  mouse_key = pygame.mouse.get_pressed()
  if mouse_key[0]:
    mouse_pos = pygame.mouse.get_pos()
    if player.collidepoint(mouse_pos) and not dragging:
      dragging = True
      offset_x = player_x - mouse_pos[0]
      offset_y = player_y - mouse_pos[1]
  else:
    dragging = False


  ball_position = pygame.Vector2(ball_x,ball_y)
  player_position = pygame.Vector2(player_x,player_y)
  enemy_position = pygame.Vector2(enemy_x,enemy_y)

  if ball_position.distance_to(player_position) <= player_radius + ball_radius:
    ball_moving= True
    ball_offset_x = ball_x - player_x
    ball_offset_y = ball_y - player_y
    direction = pygame.Vector2(ball_offset_x,ball_offset_y)
    if direction.length()!=0:
      direction = direction.normalize()
      print(direction)
      player_velocity = pygame.Vector2(
          player_x - prev_player_x,
          player_y - prev_player_y
      )

      speed = player_velocity.length()
      ball_velocity = direction * speed

  if ball_position.distance_to(enemy_position) <= enemy_radius + ball_radius:
    ball_offset_x = ball_x - enemy_x
    ball_offset_y = ball_y - enemy_y

    ball_direction_by_enemy = pygame.Vector2(ball_offset_x,ball_offset_y)
    if ball_direction_by_enemy.length()!= 0:
      ball_direction_by_enemy = ball_direction_by_enemy.normalize()

      speed_x = enemy_x - prev_enemy_x
      speed_y = enemy_y - prev_enemy_y

      enemy_velocity = pygame.Vector2(speed_x,speed_y)

      speed = enemy_velocity.length()
      ball_velocity = direction * 5 + enemy_velocity * 0.5




  prev_player_x = player_x
  prev_player_y = player_y
  prev_enemy_x = enemy_x
  prev_enemy_y = enemy_y
  pygame.display.flip()

  clock.tick(60)


pygame.quit()