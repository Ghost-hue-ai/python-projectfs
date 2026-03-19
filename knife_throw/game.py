import pygame
import math

pygame.init()
SCREEN_W, SCREEN_H = 600, 600
screen = pygame.display.set_mode((SCREEN_W, SCREEN_H))
clock = pygame.time.Clock()
FPS = 60
angle = 0

surface = pygame.Surface((200,200))
pygame.draw.rect(surface,"red",(0,0,200,200),5)
surface_rectangle = surface.get_rect(center = (SCREEN_W/2,SCREEN_H/2))
cx,cy = surface_rectangle.centerx,surface_rectangle.centery

##bullet
dx = 0
dy = 0
bullet = pygame.Rect(0,0,20,30)
bullet.x = SCREEN_W /2
bullet.y = SCREEN_H - 50
collided = False
run = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    angle += 1 
    rad = math.radians(-1)
    print(rad)
    
    if collided:
         

        new_x = dx * math.cos(rad) - dy * math.sin(rad)
        new_y = dx * math.sin(rad) + dy * math.cos(rad)

        offset_x = cx + new_x 
        offset_y = cy + new_y
        bullet.x , bullet.y = offset_x,offset_y
        dx,dy = new_x,new_y
    else:
        bullet.y -= 2
    
    rotated_surface = pygame.transform.rotozoom(surface,angle,1)
    rotated_surface_rect = rotated_surface.get_rect(center = surface_rectangle.center)
    if bullet.colliderect(rotated_surface_rect) and not collided:
        dx =  bullet.x - cx
        dy =  bullet.y - cy 
        collided = True
        

    screen.fill("white")
    screen.blit(rotated_surface,rotated_surface_rect)
    pygame.draw.rect(screen,"red",bullet)


    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
