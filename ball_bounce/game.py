import pygame
pygame.init()
clock = pygame.time.Clock()


SCREEN_W = 600
SCREEN_H = 600
FPS = 60
screen = pygame.display.set_mode((SCREEN_W,SCREEN_H))


#ball
grounded = False
ball = pygame.Rect(0,0,10,10)
ball.x = SCREEN_W/2 + 20
ball.y = SCREEN_H/2 -10
initial_y = SCREEN_H/2 - 10
ball_vel_y = 0
GRAVITY = 0.5
JUMP_FORCE = -10
#tiles
tiles = []
tiles_spacing = 60
tile_x = SCREEN_W
tile_y = 0
tile_speed = 2
current_tile = None

game_start = False
running = True
for n in range(20):
  tile = pygame.Rect(tile_x,tile_y,70,10)
  tile_y += tiles_spacing
  tile_x -= tiles_spacing
  tiles.append(tile)
  
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_h:
                game_start = True
            if event.key == pygame.K_SPACE and grounded:
                ball_vel_y = JUMP_FORCE
                grounded = False  # detach from tile
                current_tile = None

    # 1. Move tiles first
    if game_start:
        for tile in tiles:
            dx = -tile_speed
            dy = tile_speed
            tile.x += dx
            tile.y += dy

            # move ball with tile if standing on it
            if tile == current_tile:
                ball.x += dx
                ball.y += dy

            if tile.y >= SCREEN_H:
                tile.x = SCREEN_W
                tile.y = 0

    # 2. Apply gravity
    if not grounded:
        ball_vel_y += GRAVITY
    ball.y += ball_vel_y

    # 3. Collision

    for tile in tiles:
        if ball.colliderect(tile) and ball_vel_y >= 0:
            ball.bottom = tile.top
            ball_vel_y = 0
            grounded = True
            current_tile = tile

    # 4. No extra movement here! Ball already moved with tile

    screen.fill("black")
    for tile in tiles:
        pygame.draw.rect(screen, "red", tile)
    pygame.draw.rect(screen, "white", ball)

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()