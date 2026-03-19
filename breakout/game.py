import pygame

pygame.init()

clock = pygame.time.Clock()

##CONSTANTS
SCREEN_WIDTH = 500
SCREEN_HEIGHT = 500
CENTER_X = SCREEN_WIDTH /2
CENTER_Y = SCREEN_HEIGHT /2

##screen
screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))


#paddle variable
paddle_x =  CENTER_X
paddle_y = SCREEN_HEIGHT-20
paddle_speed = 10


##Rectangles
paddle = pygame.Rect(0,0,70,10)
paddle.center = (paddle_x,paddle_y)


#ball variable
ball_radius = 7 
ball_x = paddle.centerx
ball_y = paddle.top - ball_radius
ball_speed_x = 6
ball_speed_y = 8
ball_bounced = False


#bricks variables
bricks = []
brick_rows = 5
brick_col = 8
brick_width = 50
brick_height = 10
brick_spacing = 5
brick_point = 50
top_offset = 50 

#boundary
right_boundary = SCREEN_WIDTH 
left_boundary = 0
top_boundary = 0
botton_boundary = SCREEN_HEIGHT

#text
score = 0
font = pygame.font.Font(None,50)
game_over_text = font.render("GAME OVER",True,"white")
game_over_text_rect = game_over_text.get_rect(center = (CENTER_X,CENTER_Y))
secondary_font = pygame.font.Font(None,16)
game_restart_text = secondary_font.render("Press space to restart the game.",True,"white")
game_restart_text_rect = game_restart_text.get_rect(center = (CENTER_X , CENTER_Y + 50))




def generate_bricks():
  for row in range(brick_rows):
    for col in range(brick_col):
      x = col * (brick_width + brick_spacing) + brick_spacing
      y = row * (brick_height + brick_spacing) + top_offset
      brick = pygame.Rect(x,y,brick_width,brick_height)
      bricks.append(brick)

def reset_value():
  global ball_x, ball_y, ball_speed_x, ball_speed_y, ball_bounced
  global score, paddle, bricks, ball_fall_count, game_active
  ball_x = paddle.centerx
  ball_y = paddle.top + ball_radius  
  ball_speed_y = 8
  ball_speed_x = 6
  ball_bounced = False
  score = 0
  paddle_x =  CENTER_X
  paddle_y = SCREEN_HEIGHT-20
  bricks = []
  ball_fall_count = 3
  game_active = True
  generate_bricks()
generate_bricks()

running = True
game_active = True
ball_fall_count = 3

while running:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False
    
    if not game_active:
      if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_SPACE:
          print("key pressed")
          reset_value()
          
    

    if game_active:
      if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_UP:
          ball_bounced = True



  if game_active:
    if ball_bounced:
      ball_x += ball_speed_x
      ball_y -= ball_speed_y
    else:
      ball_x = paddle.centerx
      ball_y = paddle.top - ball_radius
    

    
    ## checking ball colliding with the wall
    if ball_x + ball_radius >= right_boundary:
      ball_speed_x *= -1
      ball_x = right_boundary - ball_radius 
    if ball_x - ball_radius <= left_boundary:
      ball_speed_x *= -1
      ball_x = left_boundary + ball_radius
    if ball_y + ball_radius <= top_boundary:
      ball_speed_y *= -1
      ball_y = top_boundary + ball_radius
    if ball_y - ball_radius >= botton_boundary:
      ball_fall_count -=1
      x = paddle.centerx
      y = paddle.top - ball_radius
      ball_x = x
      ball_y = y
      ball_speed_x = 6
      ball_speed_y = 8
      ball_bounced = False
    

    ball_rect = pygame.Rect(ball_x - ball_radius , ball_y - ball_radius , ball_radius*2 ,ball_radius*2)
    for brick in bricks:
      if brick.colliderect(ball_rect):
        bricks.remove(brick)
        score += brick_point
        ball_speed_y *= -1
        offset = (ball_x - brick.left)/brick.width
        ball_speed_x = offset*6 

    ## checking if the ball collides with the paddle
    if paddle.colliderect(ball_rect):
      ball_speed_y *= -1
      offset = (ball_x - paddle.left) /paddle.width
      ball_speed_x = offset*6



    #checking for player's input for paddle movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_a] or keys[pygame.K_LEFT]:
      paddle.centerx -= paddle_speed
    if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
      paddle.centerx += paddle_speed
    

    #clamping paddle
    paddle.right = min(paddle.right,right_boundary)
    paddle.left = max(paddle.left,left_boundary)

    screen.fill("black")


    score_text = font.render(f"Score : {score}",True,"white")
    score_text_rect = score_text.get_rect(center= (CENTER_X , 20))
    screen.blit(score_text,score_text_rect)
    #drawing bricks
    for brick in bricks:
      pygame.draw.rect(screen,"white",brick)

      


    #drawing paddle
    pygame.draw.rect(screen,"white",paddle)
    #drawing ball
    pygame.draw.circle(screen,"white",(ball_x , ball_y),ball_radius)

    if ball_fall_count == 0:
      game_active = False
    
  else:
    screen.fill("black")

    score_text = font.render(f"score : {score}",True,"white")
    score_text_rect = score_text.get_rect(center= (CENTER_X , CENTER_Y-50))
    screen.blit(score_text,score_text_rect)
    screen.blit(game_over_text,game_over_text_rect)
    screen.blit(game_restart_text,game_restart_text_rect)


  pygame.display.flip() 
  clock.tick(60)

pygame.quit()

