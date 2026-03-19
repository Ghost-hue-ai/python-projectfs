import pygame

pygame.init()
clock  = pygame.time.Clock()

#Constants
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 500
CENTER_X = SCREEN_WIDTH/2
CENTER_Y = SCREEN_HEIGHT/2
CENTER_LINE_START = (CENTER_X,0)
CENTER_LINE_END = (CENTER_X,SCREEN_HEIGHT)
LEFT_PAD_Y = CENTER_Y
LEFT_PAD_X = 20
BALL_RADIUS = 7

#screen
screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))


#Game State
running = True
game_active = True

#Variables

right_pad_y = CENTER_Y
right_pad_x = SCREEN_WIDTH - 20
ball_x = CENTER_X
ball_y = CENTER_Y
ball_speed_x = 10
ball_speed_y = 9

last_winner = None
player_score = 0
ai_score = 0

#Surfaces /Rectangles

#left_pad
left_pad = pygame.Rect(0,0,20,70)
left_pad.center = (LEFT_PAD_X,LEFT_PAD_Y)
#right_pad
right_pad = pygame.Rect(0,0,20 , 70)
right_pad.center = (right_pad_x , right_pad_y)
#boundaries
top_boundary = pygame.Rect(0,0,SCREEN_WIDTH , 20 )
bottom_boundary = pygame.Rect(0,SCREEN_HEIGHT - 20,SCREEN_WIDTH,20)


#text
text_font= pygame.font.Font(None,12)



while running:

  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False
    
  if game_active:
    screen.fill("black")

    ball_x += ball_speed_x
    ball_y += ball_speed_y
  
    #for right_pad movement
   


    if ball_speed_x > 0 :
      dy = ball_y - right_pad.centery
      if abs(dy) > 12:
        right_pad.centery += 8 if dy > 0 else -8

    
    #ball collide checking
    if ball_y - BALL_RADIUS <= top_boundary.bottom:
        ball_speed_y *= -1
        ball_y = top_boundary.bottom + BALL_RADIUS

    if ball_y + BALL_RADIUS >= bottom_boundary.top:
        ball_speed_y *= -1
        ball_y = bottom_boundary.top - BALL_RADIUS

    right_pad.top = max(top_boundary.bottom,right_pad.top)
    right_pad.bottom = min(bottom_boundary.top,right_pad.bottom)
    #collide with paddle
    # Left paddle
    if left_pad.collidepoint(ball_x - BALL_RADIUS, ball_y):
        ball_speed_x *= -1
        offset = (ball_y - left_pad.centery) / (left_pad.height / 2)
        ball_speed_y = offset * 8
        ball_x = left_pad.right + BALL_RADIUS

    # Right paddle
    if right_pad.collidepoint(ball_x + BALL_RADIUS, ball_y):
        ball_speed_x *= -1
        offset = (ball_y - right_pad.centery) / (right_pad.height / 2)
        ball_speed_y = offset * 8
        ball_x = right_pad.left - BALL_RADIUS


    #score checking
    if ball_x <= -10:
      ball_x = CENTER_X
      ball_y = CENTER_Y
      last_winner = "AI"
      ball_speed_x = 8
      ai_score+=1
    if ball_x >= SCREEN_WIDTH +10:
      ball_x = CENTER_X
      ball_y = CENTER_Y
      last_winner = "player"
      ball_speed_x = -8
      player_score +=1
      


    #for player input
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]: left_pad.y -= 10
    if keys[pygame.K_s] : left_pad.y += 10

    #setting boundaries for left_pad
    left_pad.top = max(top_boundary.bottom , left_pad.top)
    left_pad.bottom = min(bottom_boundary.top , left_pad.bottom)
    

    #drawing game center
    pygame.draw.line(screen,"#b5adac",CENTER_LINE_START,CENTER_LINE_END,4)

    #drawing scoreText
    player_score_text = text_font.render(f"SCORE : {player_score}",False,"white")
    player_score_text_rect = player_score_text.get_rect(center = (CENTER_X - 200 , top_boundary.bottom + 20))
    ai_score_text = text_font.render(f"SCORE : {ai_score}",False ,"white")
    ai_score_text_rect = ai_score_text.get_rect(center = (CENTER_X + 200,top_boundary.bottom + 20))
    screen.blit(player_score_text,player_score_text_rect)
    screen.blit(ai_score_text,ai_score_text_rect)
    #drawing boundaries:
    pygame.draw.rect(screen,"white",top_boundary)
    pygame.draw.rect(screen,"white",bottom_boundary)

    #drawing pads
    
    pygame.draw.rect(screen ,"white",left_pad) #left_pad
    pygame.draw.rect(screen , "white", right_pad) #right_pad

    

    #drawing ball
    pygame.draw.circle(screen,"white",(ball_x,ball_y),BALL_RADIUS)

  else:
    pass
    
  pygame.display.flip()
  clock.tick(60)


pygame.quit()