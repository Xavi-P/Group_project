import pygame
import sys

player_1_score=0
player_2_score=0

pygame.init()

# Screen settings
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong Game")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Paddle settings
paddle_width, paddle_height = 10, 100
paddle_speed = 6

# Ball settings
ball_size = 18
ball_speed_x = 5
ball_speed_y = 5

# Make paddles and ball
player = pygame.Rect(50, HEIGHT // 2 - paddle_height // 2, paddle_width, paddle_height)
opponent = pygame.Rect(WIDTH - 60, HEIGHT // 2 - paddle_height // 2, paddle_width, paddle_height)
ball = pygame.Rect(WIDTH // 2, HEIGHT // 2, ball_size, ball_size)

clock = pygame.time.Clock()

# Game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Player movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP] and player.top > 0:
        player.y -= paddle_speed
    if keys[pygame.K_DOWN] and player.bottom < HEIGHT:
        player.y += paddle_speed

    # AI
    if opponent.centery < ball.centery:
        opponent.y += paddle_speed
    if opponent.centery > ball.centery:
        opponent.y -= paddle_speed

    # Ball movement
    ball.x += ball_speed_x
    ball.y += ball_speed_y

    # Collision with top/bottom
    if ball.top <= 0 or ball.bottom >= HEIGHT:
        ball_speed_y *= -1

    # Collision with paddles
    if ball.colliderect(player) or ball.colliderect(opponent):
        ball_speed_x *= -1

    # Reset ball if it goes off screen
    if ball.left <= 0 :
        player_2_score+=1
        print(f"Player 2's Score: {player_2_score}")
        ball.center = (WIDTH // 2, HEIGHT // 2)
        ball_speed_x *= -1

    
    
    if ball.right >= WIDTH:
        player_1_score+=1
        print(f"Player 1's Score: {player_1_score}")
        ball.center = (WIDTH // 2, HEIGHT // 2)
        ball_speed_x *= -1

    # Screen
    screen.fill(BLACK)
    pygame.draw.rect(screen, WHITE, player)
    pygame.draw.rect(screen, WHITE, opponent)
    pygame.draw.ellipse(screen, WHITE, ball)
    pygame.draw.aaline(screen, WHITE, (WIDTH // 2, 0), (WIDTH // 2, HEIGHT))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()

