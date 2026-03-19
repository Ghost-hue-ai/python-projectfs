import pygame

pygame.init()
clock = pygame.time.Clock()

##Screen constants
SCREEN_HEIGHT = 500
SCREEN_WIDTH = 1200
CENTER_X = SCREEN_WIDTH /2
CENTER_Y = SCREEN_HEIGHT /2

screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))



#player
player_x = CENTER_X
player_y = CENTER_Y
player_radius =20
player_speed_x = 6
player_speed_y = 6

#boundary
top_boundary = 0
left_boundary = 0
right_boundary = SCREEN_WIDTH
bottom_boundary = SCREEN_HEIGHT

#enemy
enemy_x = player_x - 200
enemy_y = player_y - 200
enemy_radius = 15
enemy_speed_x = 4
enemy_speed_y = 4


#score
ai_wins = 0
player_wins = 0
winner = None
#texts
primary_font = pygame.font.Font(None,50)
secondary_font = pygame.font.Font(None,20)
game_over_text = primary_font.render("Game Over",True,"black")
game_over_text_rect =  game_over_text.get_rect(center=(CENTER_X,CENTER_Y))
try_again_text = secondary_font.render("Try Again",True,"black")
try_again_text_rect = try_again_text.get_rect(center = (CENTER_X ,CENTER_Y + 50 ))
menu_text = secondary_font.render("menu",True,"black")
menu_text_rect = menu_text.get_rect(center = (SCREEN_WIDTH - 50,50))
play_again_text = secondary_font.render("Play Again",True,"black")
play_again_text_rect = play_again_text.get_rect(center = (CENTER_X,CENTER_Y))

choose_difficulty_text = primary_font.render("Difficulty",True,"black")
choose_difficulty_text_rect = choose_difficulty_text.get_rect(center = (CENTER_X - 20,CENTER_Y - 50))
easy_difficulty_text = primary_font.render("Easy",True,"black")
easy_difficulty_text_rect = easy_difficulty_text.get_rect(center = (CENTER_X,CENTER_Y))
medium_difficulty_text = primary_font.render("Medium",True,"black")
medium_difficulty_text_rect = medium_difficulty_text.get_rect(center = (CENTER_X,CENTER_Y+50))
hard_difficulty_text = primary_font.render("Hard",True,"black")
hard_difficulty_text_rect = hard_difficulty_text.get_rect(center = (CENTER_X,CENTER_Y+100))

#game variablessd
running = True
game_active = False
game_state = "Menu"
difficulty = "Easy"
start_time = pygame.time.get_ticks()
time_limit = 6


def reset_player():
  global player_x ,player_y ,enemy_x ,enemy_y
  player_x = CENTER_X
  player_y = CENTER_Y
  enemy_x = player_x - 200
  enemy_y = player_y - 200

def reset_game_variables():
  global ai_wins , player_wins ,player_x , player_y , enemy_x,enemy_y
  player_x = CENTER_X
  player_y = CENTER_Y
  enemy_x = player_x - 200
  enemy_y = player_y - 200
  ai_wins = 0
  player_wins = 0
  start_time = pygame.time.get_ticks()

def restart_game():
  global ai_wins , player_wins ,player_x , player_y , enemy_x,enemy_y,game_active,game_state
  player_x = CENTER_X
  player_y = CENTER_Y
  enemy_x = player_x - 200
  enemy_y = player_y - 200
  ai_wins = 0
  player_wins = 0
  game_active = True
  game_state = "Playing"



while running:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False

    if not game_active:
      if event.type == pygame.MOUSEBUTTONDOWN:
        mouse_pos = pygame.mouse.get_pos()
        if game_state == "Over":
          if winner == "AI":
            if try_again_text_rect.collidepoint(mouse_pos):
              restart_game()
              print("Playing",game_state)
          else:
            if play_again_text_rect.collidepoint(mouse_pos):
              restart_game()
          
          if menu_text_rect.collidepoint(mouse_pos):
            game_state = "Menu"
            game_active = False
        elif game_state == "Menu":
          if easy_difficulty_text_rect.collidepoint(mouse_pos):
            reset_game_variables()
            game_state  = "Playing"
            game_active = True
            print("Easy",mouse_pos)
          elif medium_difficulty_text_rect.collidepoint(mouse_pos):
            reset_game_variables()

            enemy_speed_x = 7
            enemy_speed_y = 7
            player_speed_x = 9
            player_speed_y = 9
            game_state  = "Playing"
            game_active = True
            print("medium",mouse_pos)
          elif hard_difficulty_text_rect.collidepoint(mouse_pos):
            reset_game_variables()

            enemy_speed_x = 14.8
            enemy_speed_y = 14.8
            player_speed_x = 15
            player_speed_y = 15
            game_state  = "Playing"
            game_active = True
            print("Hard",mouse_pos)
            
  if game_active and game_state =="Playing":
    current_time = pygame.time.get_ticks()
    elapsed_time = (current_time - start_time) // 1000
    remaining_time = max(0 , elapsed_time)
    remaining_time_text = secondary_font.render(f"{remaining_time}",True,"black")
    remaining_time_text_rect = remaining_time_text.get_rect(center= (CENTER_X , 50))
    

    if elapsed_time >= time_limit:
      player_wins +=1
      reset_player()
      start_time = pygame.time.get_ticks()
      
    dx = player_x - enemy_x
    dy = player_y - enemy_y

    direction = pygame.Vector2(dx,dy)

    if direction.length():
      direction = direction.normalize()
      enemy_x += direction[0]*enemy_speed_x
      enemy_y += direction[1]*enemy_speed_y
    #input for player_movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
      player_y -= player_speed_y
    if keys[pygame.K_a]:
      player_x -= player_speed_x
    if keys[pygame.K_s]:
      player_y += player_speed_y
    if keys[pygame.K_d]:
      player_x += player_speed_x
    

    if player_y - player_radius <= top_boundary:
      player_y = top_boundary + player_radius
    if player_y + player_radius >= bottom_boundary:
      player_y = bottom_boundary - player_radius
    if player_x - player_radius <= left_boundary:
      player_x =left_boundary + player_radius
    if player_x + player_radius >= right_boundary:
      player_x = right_boundary - player_radius


    screen.fill("white")
    
    player_score_text = secondary_font.render(f"Player : {player_wins}",True,"black")
    player_score_text_rect = player_score_text.get_rect(center = (CENTER_X/2,50))
    enemy_score_text = secondary_font.render(f"Enemy : {ai_wins}",True,"black")
    enemy_score_text_rect = player_score_text.get_rect(center = (CENTER_X+CENTER_X/2,50))

    screen.blit(player_score_text,player_score_text_rect)
    screen.blit(enemy_score_text,enemy_score_text_rect)
    screen.blit(remaining_time_text,remaining_time_text_rect)
    #drawing player and enemy
    player = pygame.draw.circle(screen,"black",(player_x,player_y),player_radius)
    enemy = pygame.draw.circle(screen ,"red",(enemy_x,enemy_y),enemy_radius)

    distance = pygame.Vector2(player_x,player_y).distance_to(pygame.Vector2(enemy_x,enemy_y))
    if distance <= player_radius + enemy_radius:
      ai_wins+=1
      reset_player()
      start_time = pygame.time.get_ticks()
    
    if ai_wins >= 3:
      game_active = False
      winner = "AI"
      game_state = "Over"
    elif player_wins >= 3:
      game_active = False
      winner = "You"
      game_state = "Over"
      
  elif not game_active and game_state == "Over":
    screen.fill("white")
    winner_text = primary_font.render(f"{winner} won",True,"black")
    winner_text_rect = winner_text.get_rect(center = (CENTER_X ,CENTER_Y - 50))
    screen.blit(winner_text,winner_text_rect)
    if winner == "AI":
      screen.blit(game_over_text,game_over_text_rect)
      screen.blit(try_again_text,try_again_text_rect)
    else:
      screen.blit(play_again_text,play_again_text_rect)
    screen.blit(menu_text,menu_text_rect)
  
  elif not game_active and game_state == "Menu":
    screen.fill("white")
    screen.blit(choose_difficulty_text,choose_difficulty_text_rect)
    screen.blit(easy_difficulty_text,easy_difficulty_text_rect)
    screen.blit(medium_difficulty_text,medium_difficulty_text_rect)
    screen.blit(hard_difficulty_text,hard_difficulty_text_rect)


  pygame.display.flip()
  clock.tick(60)


pygame.quit()

