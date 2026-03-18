import pygame
import math
import random
Screen_width=800
screen_height=500
player_start_x=370
player_start_y=380
enemy_start_x_min=380
enemy_start_y_max=380
enemy_speed_x=4
enemy_speed_y=40
Bullet_speed_y=10
collision_distance=27
pygame.init()
screen=pygame.set_mode((Screen_width,screen_height))
background=pygame.image.load("hi.jpg")
pygame.display.set_caption("Space Invaders")
icon=pygame.image.load("ufo.png")
pygame.display.set_icon(icon)
#player
playerimg=pygame.image.load("rocket.png")
playerx=player_start_x
playery=player_start_y
playerx_change=0
#enemy
enemyimg=[]
enemyx=[]
enemyy=[]
enemyx_change=[]
enemyy_change=[]
num_of_enemies=6
for i in range(num_of_enemies):
    enemyimg.append(pygame.image.load("enemy.png"))
    enemyx.append(random.randint(0,Screen_width-64))
    enemyy.append(random.randint(enemy_start_x_min,enemy_start_y_max))
    enemyx_change.append(enemy_speed_x)
    enemyy_change.append(enemy_speed_y)
#bullet
bulletimg=pygame.image.load("bullet.png")
bulletx=0
bullety=player_start_y
bulletx_change=0
bullety_change=Bullet_speed_y
bullet_state="Ready"
#score
score_value = 0
font = pygame.font.Font('freesansbold.ttf', 84)
textX = 10
textY = 10
# Game over text
over_font = pygame.font.Font('freesansbold.ttf', 64)
def show_score(x, y):
    score = font.render("Score : " + str(score_value),True, (255, 255, 255))
    screen.blit(score, (x, y))
def game_over_text():
    over_text = over_font.render("GAME OVER", True, (255, 255, 255))
    screen.blit(over_text, (200, 250))
    screen.blit(playerimg, (x, y))
def player(x, y):
    # Draw the player on the screen
    screen.blit(playerimg, (x, y))
def enemy(x, y, i):
    # Draw an enemy on the screen
    screen.blit(enemyimg[i], (x, y))
def fire_bullet(x, y):
    # Fire a bullet from the player's position
    global bullet_state
    bullet_state = "fire"
    screen.blit(bulletimg, (x + 16, y + 10))
def isCollision(enemyX, enemyY, bulletX, bulletY):
    # Check if there is a collision between the enemy and a bullet
    distance = math.sqrt((enemyX - bulletX) ** 2 + (enemyY - bulletY) ** 2)
    return distance < collision_distance

#Game loop
running = True
while running:
    screen.fill((0, 0, 0))
    screen.blit(background, (0, 0))

    for event in pygame.event.get():
      if event.type == pygame.QUIT:
          running = False
      if event.type == pygame.KEYDOWN:
          if event.key == pygame.K_LEFT:
              playerX_change = -5
          if event.key == pygame.K_RIGHT:
              playerX_change = 5
          if event.key == pygame.K_SPACE and bullet_state == "ready":
              bulletX = playerX
              fire_bullet(bulletX, bulletY)
      if event.type == pygame.KEYUP and event.key in [pygame.K_LEFT, pygame.K_RIGHT]:
          playerX_change = 0

    # Player Movement
    playerX += playerX_change
    playerX = max(0, min(playerX, Screen_width - 64))  # 64 is the size of the player

    # Enemy Movement
    for i in range(num_of_enemies):
        if enemyy[i] > 340:  # Game Over Condition
            for j in range(num_of_enemies):
                enemyy[j] = 2000
            game_over_text()
            break

        enemyx[i] += enemyx_change[i]
        if enemyx[i] <= 0 or enemyx[i] >= Screen_width - 64:
            enemyx_change[i] *= -1
            enemyy[i] += enemyy_change[i]

        # Collision Check
        if isCollision(enemyx[i], enemyy[i], bulletX, bulletY):
            bulletY = player_start_y
            bullet_state = "ready"
            score_value += 1
            enemyx[i] = random.randint(0, Screen_width - 64)
            enemyy[i] = random.randint(enemy_start_x_min, enemy_start_y_max)

        enemy(enemyy[i], enemyy[i], i)

    # Bullet Movement
    if bulletY <= 0:
        bulletY = player_start_y
        bullet_state = "ready"
    elif bullet_state == "fire":
        fire_bullet(bulletX, bulletY)
        bulletY -= bullety_change

    player(playerx, playery)
    show_score(textX, textY)
    pygame.display.update()