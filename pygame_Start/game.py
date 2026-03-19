import pygame

pygame.init()
clock = pygame.time.Clock()
screen = pygame.display.set_mode((800 , 400))

snail_x_pos = 700

font = pygame.font.Font('game1/font/Pixeltype.ttf',50)
score_text = font.render("My Game",False,(64,64,64))
score_rect = score_text.get_rect(center = (400,50))
sky_surface = pygame.image.load('game1/graphics/Sky.png').convert()
ground_surface = pygame.image.load('game1/graphics/ground.png').convert()
snail = pygame.image.load('game1/graphics/snail/snail1.png').convert_alpha()
snail_rect = snail.get_rect(midbottom=(700,300))
player = pygame.image.load("game1/graphics/Player/player_walk_1.png")

player_rect = player.get_rect(midbottom=(80,300))

player_gravity = 0
game_active = True


running = True

while running : 

  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False
    
    if event.type == pygame.KEYDOWN:
      if event.key == pygame.K_SPACE:
        if player_rect.bottom >= 300:
          player_gravity= -20
        if not game_active:
          if event.key ==  pygame.K_SPACE:
            snail_rect.x = 900
            game_active = True

    
    

  if game_active :
    screen.fill("purple")

    screen.blit(sky_surface,(0,0))  
    pygame.draw.rect(screen,"#c0e8ec",score_rect)
    pygame.draw.rect(screen,"#c0e8ec",score_rect,20)
    screen.blit(score_text,score_rect)

    screen.blit(ground_surface,(0,300))

    snail_rect.left -=4
    if(snail_rect.x <=-100):
      snail_rect.x = 900

    screen.blit(snail,snail_rect)
    player_gravity += 1
    player_rect.y += player_gravity
    if player_rect.bottom >= 300:
      player_rect.bottom = 300
      player_gravity = 0

    screen.blit(player,player_rect)

    if player_rect.colliderect(snail_rect):
      game_active = False
    
    pygame.display.flip()



  else:
    screen.fill("white")

    
    
  pygame.display.flip()
  clock.tick(60)
    

pygame.quit()