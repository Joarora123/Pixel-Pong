import pygame
import sys
import random

# Configs
height=500
width=800

paddle_width=10
paddle_height=70
ball_size=10

paddle_speed=5
ball_speed=5

color_white=(255,255,255)
color_black=(0,0,0)
color_red=(255,0,0)
color_blue=(0,0,255)


pygame.init()

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Pixel Pong")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 30)

# Objects
player = pygame.Rect(40, height // 2 - paddle_height // 2, paddle_width, paddle_height)
cpu = pygame.Rect(width - 40 - paddle_width, height // 2 - paddle_height //2, paddle_width, paddle_height)
ball = pygame.Rect(width//2, height//2, ball_size, ball_size)

ball_dx = ball_speed * random.choice((1, -1))
ball_dy = ball_speed * random.choice((1, -1))

player_score = 0
cpu_score = 0

is_game_over = False
winner = ""

def reset_ball_position():
    global ball_dx, ball_dy
    ball.center = (width // 2, height // 2)
    ball_dx = ball_speed * random.choice((1, -1))
    ball_dy = ball_speed * random.choice((1, -1))

def game_over(winner):
    screen.fill(color_black)
    text = pygame.font.SysFont("Arial", 50, bold=True)
    render = font.render(f"{winner}", True, color_blue if winner == "Player Wins!" else color_red)
    screen.blit(render, (width//2 - render.get_width()//2, height//2 - render.get_height()//2))

# Game Loop
while True:
    clock.tick(60)
    screen.fill(color_black)

    # Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    if not is_game_over:
        # Player Movements
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w] and player.top > 0:
            player.y -= paddle_speed
        if keys[pygame.K_s] and player.bottom < height:
            player.y += paddle_speed

        # Ball movements
        ball.x += ball_dx
        ball.y += ball_dy

    if ball.top <= 0 or ball.bottom >= height:
        ball_dy *= -1

    if ball.left <= 0 or ball.right >= width:
        ball_dx *= -1

    # Paddle Collision
    if ball.colliderect(player) or ball.colliderect(cpu):
        ball_dx *= -1

    # CPU Movements
    if cpu.centery < ball.centery:
        cpu.y += paddle_speed - 1
    if cpu.centery > ball.centery:
        cpu.y -= paddle_speed - 1


    # Scoring
    if ball.left <= 0:
        cpu_score += 1
        reset_ball_position()
    if ball.right >= width:
        player_score += 1
        reset_ball_position()

    # Game Over Condition
    if not is_game_over:
        if player_score == 11:
            is_game_over = True
            winner = "Player Wins!"
        elif cpu_score == 11:
            is_game_over = True
            winner = "CPU Wins!"

    if is_game_over:
        game_over(winner)
    else:
        # Drawing objects
        pygame.draw.rect(screen, color_blue, player)
        pygame.draw.rect(screen, color_red, cpu)
        pygame.draw.rect(screen, color_white, ball)

        # Score Display
        score_text = font.render(f"{player_score} : {cpu_score}", True, color_white)
        screen.blit(score_text, (width//2 - score_text.get_width()//2, 20))

    pygame.display.flip()
