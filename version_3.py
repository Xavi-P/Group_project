import pygame
import sys

pygame.init()

player_1_score = 0
player_2_score = 0

# Screen settings
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong Game")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Font
font = pygame.font.SysFont(None, 60)

clock = pygame.time.Clock()

# Menu Functions
def draw_menu():
    screen.fill(BLACK)

    title = font.render("PONG GAME", True, WHITE)
    play_text = font.render("PLAY", True, BLACK)
    quit_text = font.render("QUIT", True, BLACK)
    dev_text = font.render("Credits: Xavier Perez, Daniel Aucay, Jacob", True, BLACK)
    # Buttons
    play_button = pygame.Rect(WIDTH//2 - 100, 350, 200, 60)
    quit_button = pygame.Rect(WIDTH//2 - 100, 350, 200, 60)

    pygame.draw.rect(screen, WHITE, play_button)
    pygame.draw.rect(screen, WHITE, quit_button)

    # Draw text
    screen.blit(title, (WIDTH//2 - title.get_width()//2, 100))
    screen.blit(play_text, (play_button.x + 40, play_button.y + 10))
    screen.blit(quit_text, (quit_button.x + 40, quit_button.y + 10))
    screen.blit(dev_text, (dev_text.x + 0, dev_text.y + 20))
    pygame.display.flip()

    return play_button, quit_button


# Game Functions
def game():
    global player_1_score, player_2_score

    # Paddle settings
    paddle_width, paddle_height = 10, 100
    paddle_speed = 6

    # Ball settings
    ball_size = 18
    ball_speed_x = 5
    ball_speed_y = 5

    #  Making Paddles
    player = pygame.Rect(50, HEIGHT // 2 - paddle_height // 2, paddle_width, paddle_height)
    opponent = pygame.Rect(WIDTH - 60, HEIGHT // 2 - paddle_height // 2, paddle_width, paddle_height)
    ball = pygame.Rect(WIDTH // 2, HEIGHT // 2, ball_size, ball_size)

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

        # AI movement
        if opponent.centery < ball.centery:
            opponent.y += paddle_speed
        if opponent.centery > ball.centery:
            opponent.y -= paddle_speed

        # Ball movement
        ball.x += ball_speed_x
        ball.y += ball_speed_y

        # Collisions
        if ball.top <= 0 or ball.bottom >= HEIGHT:
            ball_speed_y *= -1
            
        if ball.colliderect(player) or ball.colliderect(opponent):
            ball_speed_x *= -1

        # Scoring
        if ball.left <= 0:
            player_2_score += 1
            print(f"Player 2 Score: {player_2_score}")
            ball.center = (WIDTH // 2, HEIGHT // 2)
            ball_speed_x *= -1

        if ball.right >= WIDTH:
            player_1_score += 1
            print(f"Player 1 Score: {player_1_score}")
            ball.center = (WIDTH // 2, HEIGHT // 2)
            ball_speed_x *= -1

 # Draw
        screen.fill(BLACK)
        pygame.draw.rect(screen, WHITE, player)
        pygame.draw.rect(screen, WHITE, opponent)
        pygame.draw.ellipse(screen, WHITE, ball)
        pygame.draw.aaline(screen, WHITE, (WIDTH // 2, 0), (WIDTH // 2, HEIGHT))

        pygame.display.flip()
        clock.tick(60)

# Main Loop
in_menu = True

while True:
    if in_menu:
        play_button, quit_button, dev_text = draw_menu()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()

                if play_button.collidepoint(mouse_pos):
                    in_menu = False
                    game()

                if quit_button.collidepoint(mouse_pos):
                    pygame.quit()
                    sys.exit()
