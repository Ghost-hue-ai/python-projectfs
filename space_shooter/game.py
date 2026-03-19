import pygame
pygame.init()

clock = pygame.time.Clock()


SCREEN_W,SCREN_H = 500,800

screen = pygame.display.set_mode((SCREEN_W,SCREN_H))

#font 
text_font = pygame.font.Font(None,30)
score = 0

#player
player = pygame.Rect(SCREEN_W/2 , SCREN_H-100 ,30,50)
player_speed = 6
#bullet
bullet = pygame.Rect(1000,1000,5,10)
bullet_speed = -8
bullets =[]
#enemy
enemy_rect = pygame.Rect(50,-100,40,20)
enemys = []
count = 0
enemys.append([enemy_rect,10])

running = True
while running:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False
    
    if event.type ==pygame.KEYDOWN:
      if event.key == pygame.K_SPACE:
        new_bullet = bullet.copy()
        new_bullet.centerx = player.centerx
        new_bullet.bottom = player.top
        bullets.append(new_bullet)


  count += 1
  if count >= 120:
    new_enemy =pygame.Rect(50,-100,40,20)
    new_enemy.x = 50
    new_enemy.y = -100
    enemys.append([new_enemy,6])
    count = 0
  
  for enemy in enemys:
    enemy[0].x +=enemy[1] 
    if enemy[0].x >= SCREEN_W:
      enemy[1] *= -1
      enemy[0].y += 50
    elif enemy[0].x <= 0:
      enemy[1] *= -1
      enemy[0].y += 50

  keys = pygame.key.get_pressed()
  if keys[pygame.K_LEFT] or keys[pygame.K_a]:
    player.x -= player_speed
  if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
    player.x += player_speed
  
  
  for bullet in bullets:
    if bullet.y != 1000:
      bullet.y += bullet_speed
    if bullet.y <=-10:
      bullets.remove(bullet)
  player.x = max(0 , min(player.x , SCREEN_W-30))
  
  screen.fill("black")
  
  
  score_text = text_font.render(f"Score : {score}",True,"white")
  score_text_rect = score_text.get_rect(center = (50,50))
  screen.blit(score_text,score_text_rect)
  pygame.draw.rect(screen,"red",player)
  for enemy in enemys:
    pygame.draw.rect(screen,"blue",enemy[0])
  for bullet in bullets:
    pygame.draw.rect(screen,"yellow",bullet)
  pygame.display.flip()

  for bullet in bullets:
    for enemy in enemys:
      if bullet.colliderect(enemy[0]):
        enemys.remove(enemy)
        bullets.remove(bullet)

        score += 50
  
  for enemy in enemys:
    if player.colliderect(enemy[0]):
      running = False
  clock.tick(60)

pygame.quit()