import pygame
import sys
from pygame import mixer

pygame.init()

# This is the stuff for the screen
width = 1200 
height = 1000
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Pong Game")

# Create fonts
font = pygame.font.SysFont(None,80)
endgamefont = pygame.font.SysFont(None, 100)

# Load sound
mixer.init()
mixer.music.load('music.wav')
mixer.music.play()
bounce_sound = pygame.mixer.Sound('bounce.wav')
goalsound = pygame.mixer.Sound('goal.wav')


# Reset game variables
xpos = width - 40
ypos = height / 2 - 25

xpos2 = width - 1170
ypos2 = height / 2 - 25

direct1 = "stop"
direct2 = "stop"

# Ball stuff
ballx = width / 2
bally = height / 2
vx = 0.5
vy = 0.5
bcolour = (0, 0, 200)

# this is making the score as a varible
left_score = 0
right_score = 0

# Game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                direct1 = "up"
            if event.key == pygame.K_DOWN:
                direct1 = "down"
            if event.key == pygame.K_w:
                direct2 = "up"
            if event.key == pygame.K_s:
                direct2 = "down"
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_UP or event.key == pygame.K_DOWN:
                direct1 = "stop"
            if event.key == pygame.K_w or event.key == pygame.K_s:
                direct2 = "stop"
                #game over
    if left_score == 10 or right_score == 10:
        endgame = endgamefont.render("GAME OVER", True, (255,255,255))
        screen.blit(endgame, (width/2 -220, height/2 - 150))
        if left_score == 10:
            winfont = font.render("Red Player Wins!", True, (200, 5, 50))
            screen.blit(winfont, (width/2 - 230, height/2 - 50))
            pygame.display.flip()
            pygame.time.wait(4000)
            pygame.quit()
            sys.exit()
        else:
            winfont = font.render("Blue Player Wins!", True, (0, 0, 200))
            screen.blit(winfont, (width / 2 - 230, height / 2 - 50))
            pygame.display.flip()
            pygame.time.wait(4000)
            pygame.quit()
            sys.exit()


    # Display - for the paddles and ball
    screen.fill((0, 0, 0))
    paddle1 = pygame.draw.rect(screen, (0, 0, 200), (xpos, ypos, 15, 100))
    paddle2 = pygame.draw.rect(screen, (200, 5, 50), (xpos2, ypos2, 15, 100))
    ball = pygame.draw.rect(screen, bcolour , (ballx, bally, 12, 12))

    # Draw the score
    left_score_text = font.render(str(left_score), True, (200, 5, 50))
    right_score_text = font.render(str(right_score), True, (0, 0, 200))
    screen.blit(left_score_text, (width / 2 - 70, 20))
    screen.blit(right_score_text, (width / 2 + 20, 20))
    pygame.display.flip()

    # Logic:

    # Paddle movement
    if direct1 == "up" and ypos > 0:
        ypos -= 1
    if direct1 == "down" and ypos < height - 100:
        ypos += 1
    if direct2 == "up" and ypos2 > 0:
        ypos2 -= 1
    if direct2 == "down" and ypos2 < height - 100:
        ypos2 += 1

    # Ball movement, adding to the score, and respawning the ball
    ballx += vx
    bally += vy
    if ballx > width:
        ballx = width / 2
        bally = height / 2
        left_score += 1
        goalsound.play()
    if ballx < 0:
        ballx = width / 2
        bally = height / 2
        right_score += 1
        goalsound.play()
    if bally > height or bally < 10:
        vy *= -1

    # collision stuff
    collide = pygame.Rect.colliderect(paddle1, ball)
    collide2 = pygame.Rect.colliderect(paddle2, ball)
    if collide:
        vx *= -1
        ballx-= 10
        bounce_sound.play()
        bcolour = (0, 0, 200)
    if collide2:
        vx *= -1
        ballx += 10
        bounce_sound.play()
        bcolour= (200, 5, 50)