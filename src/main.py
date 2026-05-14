import math
import random
import pygame

# Initialize pygame
pygame.init()

# Create screen
screen = pygame.display.set_mode((800, 600))

# Background
background = pygame.image.load('../img/Background.jpg')

# Caption and Icon
pygame.display.set_caption("Space Invader")
icon = pygame.image.load('../img/player.png')
pygame.display.set_icon(icon)

# Player
playerImg = pygame.image.load('../img/player.png')
playerX = 370
playerY = 480
playerX_change = 0

# Enemy
enemyImg = []
enemyX = []
enemyY = []
enemyX_change = []
enemyY_change = []
num_of_enemies = 6

for i in range(num_of_enemies):
    enemyImg.append(pygame.image.load('../img/enemy.png'))
    enemyX.append(random.randint(0, 736))
    enemyY.append(random.randint(50, 150))
    enemyX_change.append(4)
    enemyY_change.append(40)

# Bullet
bulletImg = pygame.image.load('../img/bullet.png')
bulletX = 0
bulletY = 480
bulletX_change = 0
bulletY_change = 10
bullet_state = "ready"

# Score
score_value = 0
font = pygame.font.Font('freesansbold.ttf', 32)
textX = 10
textY = 10

# Game Over font
over_font = pygame.font.Font('freesansbold.ttf', 64)

# FPS
clock = pygame.time.Clock()

# Show score
def show_score(x, y):
    score = font.render("Score : " + str(score_value), True, (255, 255, 255))
    screen.blit(score, (x, y))

# Game over text
def game_over_text():
    over_text = over_font.render("GAME OVER", True, (255, 255, 255))
    screen.blit(over_text, (200, 250))

# Draw player
def player(x, y):
    screen.blit(playerImg, (x, y))

# Draw enemy
def enemy(x, y, i):
    screen.blit(enemyImg[i], (x, y))

# Fire bullet
def fire_bullet(x, y):
    global bullet_state

    bullet_state = "fire"

    screen.blit(bulletImg, (x + 16, y + 10))

# Collision detection
def isCollision(enemyX, enemyY, bulletX, bulletY):

    distance = math.sqrt(
        math.pow(enemyX - bulletX, 2) +
        math.pow(enemyY - bulletY, 2)
    )

    return distance < 27

# Game Loop
running = True

while running:

    # FPS limit
    clock.tick(60)

    # Background color
    screen.fill((0, 0, 0))

    # Background image
    screen.blit(background, (0, 0))

    # Events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Key pressed
        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_LEFT:
                playerX_change = -5

            if event.key == pygame.K_RIGHT:
                playerX_change = 5

            if event.key == pygame.K_SPACE:

                if bullet_state == "ready":

                    # Get current spaceship position
                    bulletX = playerX

                    fire_bullet(bulletX, bulletY)

        # Key released
        if event.type == pygame.KEYUP:

            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                playerX_change = 0

    # Player movement
    playerX += playerX_change

    # Player boundaries
    if playerX <= 0:
        playerX = 0

    elif playerX >= 736:
        playerX = 736

    # Enemy movement
    for i in range(num_of_enemies):

        # Game Over
        if enemyY[i] > 440:

            for j in range(num_of_enemies):
                enemyY[j] = 2000

            game_over_text()
            break

        # Enemy movement
        enemyX[i] += enemyX_change[i]

        if enemyX[i] <= 0:
            enemyX_change[i] = 4
            enemyY[i] += enemyY_change[i]

        elif enemyX[i] >= 736:
            enemyX_change[i] = -4
            enemyY[i] += enemyY_change[i]

        # Collision
        collision = isCollision(
            enemyX[i],
            enemyY[i],
            bulletX,
            bulletY
        )

        if collision:

            bulletY = 480
            bullet_state = "ready"

            score_value += 1

            enemyX[i] = random.randint(0, 736)
            enemyY[i] = random.randint(50, 150)

        # Draw enemy
        enemy(enemyX[i], enemyY[i], i)

    # Bullet movement
    if bulletY <= 0:

        bulletY = 480
        bullet_state = "ready"

    if bullet_state == "fire":

        fire_bullet(bulletX, bulletY)

        bulletY -= bulletY_change

    # Draw player
    player(playerX, playerY)

    # Draw score
    show_score(textX, textY)

    # Update display
    pygame.display.update()