import pygame
from random import randint
pygame.init()
clock = pygame.time.Clock()

SCREEN_W , SCREEN_H = 600 , 600
screen = pygame.display.set_mode((SCREEN_W,SCREEN_H))
GRID_SPACE = 100

large_font = pygame.font.Font(None,30)
game_over_text = large_font.render("Game Over",True,"white")
game_over_text_rect = game_over_text.get_rect(center = (SCREEN_W/2,SCREEN_H/2)) 
small_font = pygame.font.Font(None , 12)

retry_text =small_font.render("Press space to try again.",True,"white")
retry_text_rect = retry_text.get_rect(center = (SCREEN_W/2,SCREEN_H/2 + 50))

blocks = []
block_1_exists = False
block_2_exists = False
block_3_exists = False
block_4_exists = False
block_5_exists = False
block_6_exists = False
blocks_to_remove = []
running = True
game_over = False
while running:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False
    
    if event.type == pygame.KEYDOWN:
      if not game_over:
        if event.key == pygame.K_a:
          for block in blocks:
            if block[2]==1:
              if not block[3]:
                block[4] = "white"
                block[3] = True
                break
              else:
               game_over = True
        
        if event.key == pygame.K_s:
          for block in blocks:
            if block[2]==2:
              if not block[3]:
                block[4] = "white"
                block[3] = True
                break
              else:
               game_over = True
            
        if event.key == pygame.K_d:
          for block in blocks:
            if block[2]==3:
              if not block[3]:
                block[4] = "white"
                block[3] = True
                break
              else:
                game_over = True
        
        if event.key == pygame.K_j:
            for block in blocks:
              if block[2]==4:
                if not block[3]:
                  block[4] = "white"
                  block[3] = True
                  break
                else:
                  game_over = True

        if event.key == pygame.K_k:
          for block in blocks:
              if block[2]==5:
                if not block[3]:
                  block[4] = "white"
                  block[3] = True
                  break
                else:
                  game_over = True

        if event.key == pygame.K_l:
            for block in blocks:
              if block[2]==6:
                if not block[3]:
                  block[4] = "white"
                  block[3] = True
                  break
                else:
                  game_over = True

      elif game_over:
        if event.key == pygame.K_SPACE:
          game_over = False
          block_1_exists = False
          block_2_exists = False
          block_3_exists = False
          block_4_exists = False
          block_5_exists = False
          block_6_exists = False
          blocks = []
  if not game_over:
    for block in blocks:
      block[0].y += block[1]

    block_no = randint(1,6)
    if block_no == 1:
      if not block_1_exists:
        new_block = pygame.Rect(0,-100,100,150)
        speed = randint(3,5)
        blocks.append([new_block,speed,block_no,False,"black"])
        block_1_exists = True
    if block_no == 2:
      if not block_2_exists:
        new_block = pygame.Rect(100,-100,100,150)
        speed = randint(3,5)
        blocks.append([new_block,speed,block_no,False,"black"])
        block_2_exists = True
    if block_no == 3:
      if not block_3_exists:
        new_block = pygame.Rect(200,-100,100,150)
        speed = randint(3,5)
        blocks.append([new_block,speed,block_no,False,"black"])
        block_3_exists = True
      
    if block_no == 4:
      if not block_4_exists:
        new_block = pygame.Rect(300,-100,100,150)
        speed = randint(3,5)
        blocks.append([new_block,speed,block_no,False,"black"])
        block_4_exists = True
      
    if block_no == 5:
      if not block_5_exists:
        new_block = pygame.Rect(400,-100,100,150)
        speed = randint(3,5)
        blocks.append([new_block,speed,block_no,False,"black"])
        block_5_exists = True
      
    if block_no == 6:
      if not block_6_exists:
        new_block = pygame.Rect(500,-100,100,150)
        speed = randint(3,5)
        blocks.append([new_block,speed,block_no,False,"black"])
        block_6_exists = True
      


    for block in blocks:
      if block[0].y >= SCREEN_H and not block[3]:
        game_over = True
      elif block[0].y >= SCREEN_H:
        blocks_to_remove.append(block)
        if block[2] == 1:
          block_1_exists = False
        elif block[2] == 2:
          block_2_exists = False
        elif block[2] == 3:
          block_3_exists = False
        elif block[2] == 4:
          block_4_exists = False
        elif block[2] == 5:
          block_5_exists = False
        elif block[2] == 6:
          block_6_exists = False

    screen.fill((30,30,30))
    for block in blocks:
      pygame.draw.rect(screen,block[4],block[0])
    for x in range(0,SCREEN_H,GRID_SPACE):
      pygame.draw.line(screen,(80,80,80),(x,0),(x,SCREEN_W))
    
    for block in blocks_to_remove:
      blocks.remove(block)
    blocks_to_remove.clear()
  else:
    screen.fill((30,30,30))
    screen.blit(game_over_text,game_over_text_rect)
    screen.blit(retry_text,retry_text_rect)
  pygame.display.flip()
  clock.tick(60)

pygame.quit()