import pygame
from random import randint


pygame.init()
clock = pygame.time.Clock()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 500
FPS = 60

CENTER_X = SCREEN_WIDTH/2
CENTER_Y = SCREEN_HEIGHT/2

screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
pygame.display.set_caption("My Game")

#classes
class Snake_head(pygame.sprite.Sprite):
  def __init__(self,x,y):
    super().__init__()
    self.image = pygame.Surface((40,40))
    self.image.fill("blue")
    self.rect = self.image.get_rect()
    self.rect.center = (x,y)
    

class Snake_body(pygame.sprite.Sprite):
  def __init__(self,x,y):
    super().__init__()
    self.image = pygame.Surface((40,40))
    self.image.fill("orange")
    self.rect = self.image.get_rect()
    self.rect.center = (x,y)


class Snake_food(pygame.sprite.Sprite):
  def __init__(self,x,y):
    super().__init__()
    self.image = pygame.Surface((30,30))
    self.image.fill("red")
    self.rect = self.image.get_rect()
    self.rect.center = (x,y)



#groups and variables
###snake
snake_speed = 6
snake_direction = pygame.Vector2(1,0)
###snake head
snake_head_group = pygame.sprite.GroupSingle()
snake_head = Snake_head(CENTER_X-200,CENTER_Y)
snake_head_group.add(snake_head)


###snake body
snake_body= []
snake_body_group = pygame.sprite.Group()

snake_body.append(snake_head)
snake_body_group.add(snake_head)
BLOCK_SIZE = 40
for i in range(6):
    snake_body_segment = Snake_body(snake_head.rect.centerx - (i+1) * BLOCK_SIZE, snake_head.rect.centery)
    snake_body.append(snake_body_segment)
    snake_body_group.add(snake_body_segment)



###snake food

snake_food_group = pygame.sprite.GroupSingle()
food = Snake_food(CENTER_X,CENTER_Y)
snake_food_group.add(food)


#game loop
running = True
while running:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False
    
    if event.type == pygame.KEYDOWN:

      if event.key == pygame.K_UP or event.key == pygame.K_w:
        if snake_direction.y !=1:
          snake_direction.y = -1
          snake_direction.x = 0


      elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
        if snake_direction.y != -1:
          snake_direction.y = 1
          snake_direction.x = 0

      elif event.key == pygame.K_LEFT or event.key == pygame.K_a:
        if snake_direction.x != 1:
          snake_direction.y = 0
          snake_direction.x = -1


      elif event.key == pygame.K_RIGHT or event.key == pygame.K_d:
        if snake_direction.x != -1:
          snake_direction.y = 0
          snake_direction.x = 1

  if pygame.sprite.spritecollide(snake_head,snake_food_group,True):
    new_snake_segment = Snake_body(snake_body[-1].rect.x ,snake_body[-1].rect.y)
    snake_body.append(new_snake_segment)
    snake_body_group.add(new_snake_segment)
    new_food = Snake_food(randint(0,SCREEN_WIDTH),randint(0,SCREEN_HEIGHT))
    snake_food_group.add(new_food)
  
  
  # In game loop, after getting direction
  old_positions = [body.rect.topleft for body in snake_body]  # store old positions

  # Move head
  snake_head.rect.move_ip(snake_direction * snake_speed)

  # Move each body segment to where the segment in front was
  for i in range(1, len(snake_body)):
      snake_body[i].rect.topleft = old_positions[i-1]
  screen.fill("black")
  snake_food_group.draw(screen)
  snake_body_group.draw(screen)
  head_x = snake_head.rect.x
  head_y = snake_head.rect.y




  pygame.display.flip()
  clock.tick(60)


pygame.quit()



