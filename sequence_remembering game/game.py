import pygame
from random import randint
from random import sample
pygame.init()


clock  = pygame.time.Clock()

SCREEN_W,SCREEN_H = 600,600
screen = pygame.display.set_mode((SCREEN_W,SCREEN_H))

start_time = pygame.time.get_ticks()

class Block(pygame.sprite.Sprite):
  def __init__(self,x,y,pos):
    super().__init__()
    self.image = pygame.Surface((50,50))
    self.color = (255,255,255)
    self.image.fill(self.color)
    self.rect = self.image.get_rect()
    self.rect.topleft = (x,y)
    self.pos = pos
    self.click = False
  
  def check_user_click(self):
    global user_click_count,user_clicks,pattern,lives
    mouse_pressed = pygame.mouse.get_pressed()
    mouse_pos = pygame.mouse.get_pos()
    if self.rect.collidepoint(mouse_pos):
      if mouse_pressed[0]:
        if self.pos in pattern and not self.click:
          self.click = True
          self.change_block_color((0,255,0))
        elif not self.click:
          self.change_block_color((255,0,0))
        
        print(self.pos)
        if self.pos not in user_clicks:
          user_click_count += 1
          user_clicks.append(self.pos)
          if self.pos not in pattern:
            lives -=1
        print("user_clicks",user_clicks)
        print("user_clicks_count",user_click_count)

  def change_block_color(self,color):
    self.color = color
    self.image.fill(self.color)

  def update(self):
    pass
    


blocks = pygame.sprite.Group()
box_size = 50
box_space_x = 10
box_space_y = 10
row = 3
column = 3
pattern = []
user_click_count = 0
user_clicks = []
win = False
score = 0
lives = 3

font = pygame.font.Font(None,22)

def generate_blocks(row,column):
  global box_space_y 
  idx = 1
  for r in range(1,row+1 ):
    box_space_x = 10
    for c in range(1,column+1 ):
      block_x =   c * box_size + box_space_x
      block_y = r * box_size + box_space_y

      block = Block(block_x,block_y,idx)
      box_space_x += 10
      idx +=1
      blocks.add(block)
    box_space_y += 10
  
def generate_pattern(row,column):
  pattern = sample(range(1,row*column +1),row*column//2)
  
  return pattern

def check_win(pattern , user_clicks):
  pat_set = set(pattern)
  user_clicks_set = set(user_clicks)

  return pat_set.issubset(user_clicks_set)

def reset_vars():
  global pattern ,user_click_count , lives,user_clicks ,win,blocks,start_time,pattern_set,box_space_y
  pattern = []
  user_click_count = 0
  user_clicks = []
  win = False
  start_time = pygame.time.get_ticks()
  print(start_time)
  blocks.empty()
  box_space_y = 10
  pattern_set = False
  lives = 3

def level_up():
  global row , column , pattern,score
  score += 1
  row +=1
  column +=1
  generate_blocks(row,column)
  pattern = generate_pattern(row,column)

def restart_game():
  global pattern,row,score
  score = 0
  row ,column= 3 , 3
  generate_blocks(row,column)
  pattern = generate_pattern(row,column)
generate_blocks(row,column)
pattern = generate_pattern(row,column)
pattern_set = False

running = True
while running:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False
    if (event.type == pygame.MOUSEBUTTONDOWN) and pattern_set:
      for block in blocks:
        block.check_user_click()
  
  cur_time = pygame.time.get_ticks()
  if not pattern_set:
    for block in blocks:
      if block.pos in pattern:
        block.image.fill((0,255,0))
    
  
  if win:
    reset_vars()
    level_up()
  elif not win and lives ==0:
    print("loss")
    reset_vars()
    restart_game()
    
  if (((cur_time - start_time)/1000) >= 3) and not pattern_set: 
    for block in blocks:
      block.image.fill((255,255,255))
    pattern_set = True
  
  if user_click_count >= len(pattern) or lives == 0:
    win = check_win(pattern,user_clicks)
    print(win)

  screen.fill("black")
  text = font.render(f"Score : {score}",True,"white")
  text_rect = text.get_rect(center= (SCREEN_W - 100,10))
  screen.blit(text,text_rect)
  blocks.draw(screen)
  space_x = 10
  for i in range(lives):
    x = 5
    y = 10
    pygame.draw.rect(screen,"red", pygame.Rect((i*x + space_x) , y,10,10))
    space_x += 10
  
  pygame.display.flip()
  clock.tick(60)

pygame.quit()