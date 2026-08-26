import pygame
import sys
import random
import enum

# Initialize Pygame
pygame.init()

# Get full screen size
info = pygame.display.Info()
SCREEN_WIDTH, SCREEN_HEIGHT = info.current_w, info.current_h

# Grid settings (you can change these)
ROWS, COLS = 100, 100

# Compute cell size dynamically
CELL_WIDTH = SCREEN_WIDTH // COLS
CELL_HEIGHT = SCREEN_HEIGHT // ROWS
CELL_SIZE = min(CELL_WIDTH, CELL_HEIGHT)  # keep it square

# Adjust grid to fit screen
WIDTH, HEIGHT = COLS * CELL_SIZE, ROWS * CELL_SIZE

# Colors
BG_COLOR = (30, 30, 30)
LINE_COLOR = (60, 60, 60)
WHITE = (255, 255, 255)
BLACK = BG_COLOR

# Create the window (fullscreen optional: change to (WIDTH, HEIGHT) if you don’t want fullscreen)
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Scalable Grid")

clock = pygame.time.Clock()

# Store grid state
grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]
next_grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]

# Pre-render grid lines
grid_surface = pygame.Surface((WIDTH, HEIGHT))
grid_surface.fill(BG_COLOR)

for x in range(0, WIDTH, CELL_SIZE):
    pygame.draw.line(grid_surface, LINE_COLOR, (x, 0), (x, HEIGHT))
for y in range(0, HEIGHT, CELL_SIZE):
    pygame.draw.line(grid_surface, LINE_COLOR, (0, y), (WIDTH, y))

def toggle_cell(row, col, active):
    """Toggle a cell at (row, col) between black and white."""
    if 0 <= row < ROWS and 0 <= col < COLS:
        #print("toggled a cell")
        grid[row][col] = 1 if active else 0
        color = WHITE if active else BLACK
        pygame.draw.rect(
            screen,
            color,
            (col * CELL_SIZE + 1, row * CELL_SIZE + 1, CELL_SIZE - 1, CELL_SIZE - 1)
        )
        pygame.display.update(
            (col * CELL_SIZE, row * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        )

def draw_cell(row, col):
    """Draw a cell at (row, col) based on its state."""
    if 0 <= row < ROWS and 0 <= col < COLS:
        #print("drew a cell")
        color = WHITE if grid[row][col] == 1 else BLACK
        pygame.draw.rect(
            screen,
            color,
            (col * CELL_SIZE + 1, row * CELL_SIZE + 1, CELL_SIZE - 1, CELL_SIZE - 1)
        )
        pygame.display.update(
            (col * CELL_SIZE, row * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        )
def draw_grid():
    screen.blit(grid_surface, (0, 0))
    pygame.display.flip()

def get_next_grid(grid):
    #print("Getting next grid")
    next_grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]
    for y in range(ROWS):
        for x in range(COLS):
            alive_neighbors = sum(
                grid[(y + dy) % ROWS][(x + dx) % COLS]
                for dy in (-1, 0, 1)
                for dx in (-1, 0, 1)
                if (dy != 0 or dx != 0)
            )
            if grid[y][x] == 1:
                if alive_neighbors < 2:
                    next_grid[y][x] = 0
                elif alive_neighbors > 3:
                    next_grid[y][x] = 0
                else:
                    next_grid[y][x] = 1
            else:
                if alive_neighbors == 3:
                    next_grid[y][x] = 1
                else:
                    next_grid[y][x] = 0
            #if grid[y][x] != next_grid[y][x]:
            #print(f"Cell ({y}, {x}) changing from {grid[y][x]} to {next_grid[y][x]} with {alive_neighbors} alive neighbors")
    #rint("Next grid computed")
    return next_grid
def main():
    global grid
    draw_grid()

    running = False  # False = drawing mode, True = simulation mode
    mouse_down = False
    draw_value = 1  # what to draw when dragging: 1 = alive, 0 = dead

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            # Toggle between drawing and running with SPACE
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    running = not running

            # Mouse controls (only in drawing mode)
            if not running:
                if event.type == pygame.MOUSEBUTTONDOWN:
                    mouse_down = True
                    if event.button == 1:  # left click → draw alive
                        draw_value = 1
                    elif event.button == 3:  # right click → erase
                        draw_value = 0

                elif event.type == pygame.MOUSEBUTTONUP:
                    mouse_down = False

        if not running:
            # Drawing mode
            if mouse_down:
                x, y = pygame.mouse.get_pos()
                col, row = x // CELL_SIZE, y // CELL_SIZE
                grid[row][col] = draw_value
                toggle_cell(row, col, True if draw_value == 1 else False)

        else:
            # Simulation mode
            next_grid = get_next_grid(grid)
            for y in range(ROWS):
                for x in range(COLS):
                    if grid[y][x] != next_grid[y][x]:
                        toggle_cell(y, x, True if next_grid[y][x] == 1 else False)
            grid = next_grid
            clock.tick(10)  # simulation speed


if __name__ == "__main__":
    main()
    
