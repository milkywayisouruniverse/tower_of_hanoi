import pygame
import sys
import time

pygame.init()

# ---------------- CONFIG ----------------
WIDTH, HEIGHT = 800, 500
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tower of Hanoi - Stack Game")

FONT = pygame.font.SysFont("arial", 24)
BIG_FONT = pygame.font.SysFont("arial", 32)

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (70, 130, 180)
RED = (200, 50, 50)
GREEN = (50, 180, 100)

ROD_Y = 400
DISK_HEIGHT = 20
ROD_X = [200, 400, 600]

# ---------------- GAME STATE ----------------
difficulty = 3  # change to 4 or 5 for harder
rods = [list(range(difficulty, 0, -1)), [], []]
selected_disk = None
selected_rod = None
moves = 0
start_time = time.time()
score = 1000

# ---------------- FUNCTIONS ----------------
def draw_rods():
    for x in ROD_X:
        pygame.draw.rect(SCREEN, BLACK, (x - 5, 200, 10, 200))

def draw_disks():
    for rod_index, rod in enumerate(rods):
        for disk_index, disk in enumerate(rod):
            width = disk * 30
            x = ROD_X[rod_index] - width // 2
            y = ROD_Y - disk_index * DISK_HEIGHT
            pygame.draw.rect(SCREEN, BLUE, (x, y, width, DISK_HEIGHT))

def get_rod_at_pos(pos):
    for i, x in enumerate(ROD_X):
        if abs(pos[0] - x) < 60:
            return i
    return None

def draw_ui():
    time_elapsed = int(time.time() - start_time)
    timer_text = FONT.render(f"Time: {time_elapsed}s", True, BLACK)
    moves_text = FONT.render(f"Moves: {moves}", True, BLACK)
    score_text = FONT.render(f"Score: {max(score - moves * 10, 0)}", True, BLACK)

    SCREEN.blit(timer_text, (20, 20))
    SCREEN.blit(moves_text, (20, 50))
    SCREEN.blit(score_text, (20, 80))

def check_win():
    return len(rods[2]) == difficulty

# ---------------- GAME LOOP ----------------
clock = pygame.time.Clock()
running = True

while running:
    SCREEN.fill(WHITE)
    draw_rods()
    draw_disks()
    draw_ui()

    if check_win():
        win_text = BIG_FONT.render("🎉 YOU WIN! 🎉", True, GREEN)
        SCREEN.blit(win_text, (WIDTH // 2 - 120, 150))
        pygame.display.update()
        pygame.time.delay(3000)
        pygame.quit()
        sys.exit()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            rod = get_rod_at_pos(pygame.mouse.get_pos())
            if rod is not None and rods[rod]:
                selected_disk = rods[rod][-1]
                selected_rod = rod

        if event.type == pygame.MOUSEBUTTONUP:
            rod = get_rod_at_pos(pygame.mouse.get_pos())
            if rod is not None and selected_disk is not None:
                if not rods[rod] or rods[rod][-1] > selected_disk:
                    rods[selected_rod].pop()
                    rods[rod].append(selected_disk)
                    moves += 1
                selected_disk = None
                selected_rod = None

    pygame.display.update()
    clock.tick(60)

pygame.quit()
