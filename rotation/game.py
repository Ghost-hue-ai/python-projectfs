import pygame
import math
pygame.init()

clock  = pygame.time.Clock()


SCREEN_H , SCREEN_W = 800,800
screen  = pygame.display.set_mode((SCREEN_W,SCREEN_H)) 
surf_size = 300
surf = pygame.Surface((surf_size,surf_size),pygame.SRCALPHA)
circle_center,circle_center = surf_size / 2,surf_size / 2
circle_radius = 50
pygame.draw.circle(surf,"blue",(circle_center,circle_center),circle_radius)
surf_rect= surf.get_rect(center=(SCREEN_W/2,SCREEN_H/2))
angle = 0
ball_radius = 30
ball_x = surf_rect.centerx
ball_y = surf_rect.centery - circle_center - ball_radius


running = True
while running:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False
  angle +=1
  
  rotated_sur = pygame.transform.rotozoom(surf,angle,1)
  rotated_sur_rect = rotated_sur.get_rect(center = surf_rect.center)
  #for ball
  rad = math.radians(-1)

  cx,cy = rotated_sur_rect.centerx , rotated_sur_rect.centery
  mouse_pos = pygame.mouse.get_pos()

  
  vx = mouse_pos[0] - cx 
  vy = mouse_pos[1] - cy 
  mouse_pos_vector = pygame.Vector2(vx,vy)
  if mouse_pos_vector.length() != 0:
    mouse_pos_vector = mouse_pos_vector.normalize()
  else:
    mouse_vector = pygame.Vector2(1, 0) 
  
  crc_x   = cx +  mouse_pos_vector.x * circle_radius
  crc_y = cy + mouse_pos_vector.y * circle_radius

  dx = crc_x - cx
  dy = crc_y - cy

  offset_x = dx * math.cos(rad) - dy * math.sin(rad)
  offset_Y = dx * math.sin(rad) + dy * math.cos(rad)

  new_x = cx + offset_x
  new_y = cy + offset_Y 

  ball_x = new_x + (mouse_pos_vector.x * 100)
  ball_y = new_y +  (mouse_pos_vector.y * 100)

  screen.fill("white")
  screen.blit(rotated_sur,rotated_sur_rect)
  pygame.draw.circle(screen,"red",(ball_x,ball_y),20)

  pygame.display.flip()
  clock.tick(60)

pygame.quit()