import pygame
import sys

# Pygame-ni ishga tushirish
pygame.init()

# Ekran o'lchamlari
WIDTH, HEIGHT = 450, 450
LINE_WIDTH = 10
BOARD_ROWS, BOARD_COLS = 3, 3
SQUARE_SIZE = WIDTH // BOARD_COLS

# Ranglar
BG_COLOR = (28, 170, 156)
LINE_COLOR = (23, 145, 135)
CIRCLE_COLOR = (239, 231, 200)
CROSS_COLOR = (84, 84, 84)
WHITE = (255, 255, 255)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("X va O (Tic-Tac-Toe)")
screen.fill(BG_COLOR)

# Doska
board = [[None] * BOARD_COLS for _ in range(BOARD_ROWS)]

def draw_lines():
    # Gorizontal chiziqlar
    pygame.draw.line(screen, LINE_COLOR, (0, SQUARE_SIZE), (WIDTH, SQUARE_SIZE), LINE_WIDTH)
    pygame.draw.line(screen, LINE_COLOR, (0, 2 * SQUARE_SIZE), (WIDTH, 2 * SQUARE_SIZE), LINE_WIDTH)
    # Vertikal chiziqlar
    pygame.draw.line(screen, LINE_COLOR, (SQUARE_SIZE, 0), (SQUARE_SIZE, HEIGHT), LINE_WIDTH)
    pygame.draw.line(screen, LINE_COLOR, (2 * SQUARE_SIZE, 0), (2 * SQUARE_SIZE, HEIGHT), LINE_WIDTH)

def draw_figures():
    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            if board[row][col] == 'O':
                center = (int(col * SQUARE_SIZE + SQUARE_SIZE // 2), int(row * SQUARE_SIZE + SQUARE_SIZE // 2))
                pygame.draw.circle(screen, CIRCLE_COLOR, center, SQUARE_SIZE // 3, 12)
            elif board[row][col] == 'X':
                # Birinchi diagonal chiziq
                p1 = (col * SQUARE_SIZE + 30, row * SQUARE_SIZE + 30)
                p2 = (col * SQUARE_SIZE + SQUARE_SIZE - 30, row * SQUARE_SIZE + SQUARE_SIZE - 30)
                pygame.draw.line(screen, CROSS_COLOR, p1, p2, 15)
                # Ikkinchi diagonal chiziq
                p3 = (col * SQUARE_SIZE + 30, row * SQUARE_SIZE + SQUARE_SIZE - 30)
                p4 = (col * SQUARE_SIZE + SQUARE_SIZE - 30, row * SQUARE_SIZE + 30)
                pygame.draw.line(screen, CROSS_COLOR, p3, p4, 15)

def check_win(player):
    # Vertikal va Gorizontal
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] == player:
            return True
        if board[0][i] == board[1][i] == board[2][i] == player:
            return True
    # Diagonallar
    if board[0][0] == board[1][1] == board[2][2] == player:
        return True
    if board[2][0] == board[1][1] == board[0][2] == player:
        return True
    return False

def restart():
    screen.fill(BG_COLOR)
    draw_lines()
    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            board[row][col] = None

draw_lines()
player = 'X'
game_over = False

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN and not game_over:
            mouseX = event.pos[0]
            mouseY = event.pos[1]

            clicked_row = int(mouseY // SQUARE_SIZE)
            clicked_col = int(mouseX // SQUARE_SIZE)

            if board[clicked_row][clicked_col] is None:
                board[clicked_row][clicked_col] = player
                if check_win(player):
                    game_over = True
                player = 'O' if player == 'X' else 'X'
                draw_figures()

        if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
            restart()
            player = 'X'
            game_over = False

    pygame.display.flip()