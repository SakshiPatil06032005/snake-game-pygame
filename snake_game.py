import pygame
import random
import os
import sys

# -------------------------------------------
#   RESOURCE PATH (FOR EXE / NORMAL MODE)
# -------------------------------------------
def resource_path(relative_path):
    """ Get absolute path to resource (works for PyInstaller EXE) """
    try:
        base_path = sys._MEIPASS  # PyInstaller temp folder
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

pygame.init()

# -------------------------------------------
#   COLOURS
# -------------------------------------------
white = (255, 255, 255)
red = (255, 0, 0)
black = (0, 0, 0)
blue = (50, 153, 213)

# -------------------------------------------
#   SCREEN
# -------------------------------------------
screen_width = 1200
screen_height = 600
gamewindow = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 45)

# -------------------------------------------
#   DRAW TEXT
# -------------------------------------------
def screenscore(text, colour, x, y):
    screen_text = font.render(text, True, colour)
    gamewindow.blit(screen_text, [x, y])

# -------------------------------------------
#   DRAW SNAKE BLOCKS
# -------------------------------------------
def plot_snake(gamewindow, colour, snk_list, snake_size):
    for x, y in snk_list:
        pygame.draw.rect(gamewindow, colour, [x, y, snake_size, snake_size])

# -------------------------------------------
#   WELCOME SCREEN
# -------------------------------------------
def welcome():
    exit_game = False

    while not exit_game:
        gamewindow.fill(blue)
        screenscore("Welcome To Snake Game!", black, 350, 230)
        screenscore("Press SPACE to Start", black, 360, 300)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit_game = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    game_loop()

        pygame.display.update()
        clock.tick(60)

# -------------------------------------------
#   MAIN GAME LOOP
# -------------------------------------------
def game_loop():

    exit_game = False
    game_over = False

    snake_x = 45
    snake_y = 50
    velocity_x = 4
    velocity_y = 4

    snake_size = 30
    fps = 30

    score = 0

    food_x = random.randint(20, int(screen_width / 2))
    food_y = random.randint(20, int(screen_height / 2))

    snk_list = []
    snk_length = 1

    # Load highscore
    hs_path = resource_path("Highscore.txt")
    try:
        with open(hs_path, "r") as f:
            highscore = int(f.read())
    except:
        highscore = 0

    # ---------------- GAME RUNNING ----------------
    while not exit_game:

        if game_over:

            # Save highscore
            if score > highscore:
                with open(hs_path, "w") as f:
                    f.write(str(score))

            gamewindow.fill(white)
            screenscore("Game Over! Press ENTER to restart", red, 300, 250)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exit_game = True
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        welcome()

        else:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exit_game = True

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RIGHT:
                        velocity_x = 10
                        velocity_y = 0
                    if event.key == pygame.K_LEFT:
                        velocity_x = -10
                        velocity_y = 0
                    if event.key == pygame.K_UP:
                        velocity_y = -10
                        velocity_x = 0
                    if event.key == pygame.K_DOWN:
                        velocity_y = 10
                        velocity_x = 0

            snake_x += velocity_x
            snake_y += velocity_y

            # Eat food
            if abs(snake_x - food_x) < 10 and abs(snake_y - food_y) < 10:
                score += 10
                food_x = random.randint(20, int(screen_width / 2))
                food_y = random.randint(20, int(screen_height / 2))
                snk_length += 5

            gamewindow.fill(blue)
            screenscore(f"Score: {score}   Highscore: {highscore}", red, 5, 5)
            pygame.draw.rect(gamewindow, red, [food_x, food_y, snake_size, snake_size])

            head = [snake_x, snake_y]
            snk_list.append(head)

            if len(snk_list) > snk_length:
                del snk_list[0]

            # Snake hits itself
            if head in snk_list[:-1]:
                game_over = True

            # Wall collision
            if snake_x < 0 or snake_x > screen_width or snake_y < 0 or snake_y > screen_height:
                game_over = True

            plot_snake(gamewindow, black, snk_list, snake_size)

        pygame.display.update()
        clock.tick(fps)

    pygame.quit()
    quit()

# Start the game
welcome()
