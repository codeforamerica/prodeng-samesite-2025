from board import SCL, SDA
import busio
import random
import time
from PIL import Image, ImageDraw
import adafruit_ssd1305

# ------------- Set up OLED -------------
width = 128
height = 32
i2c = busio.I2C(SCL, SDA)
disp = adafruit_ssd1305.SSD1305_I2C(width, height, i2c)

# Clear display
disp.fill(0)
disp.show()

# ------------- Game of Life Setup -------------
cols = width
rows = height

# Create random initial grid
def random_grid():
    return [[random.choice([0, 1]) for _ in range(cols)] for _ in range(rows)]

# Count live neighbors
def count_neighbors(grid, x, y):
    count = 0
    for dy in [-1, 0, 1]:
        for dx in [-1, 0, 1]:
            if dx == 0 and dy == 0:
                continue
            nx, ny = (x + dx) % cols, (y + dy) % rows  # wrap edges
            count += grid[ny][nx]
    return count

# Compute next generation
def next_generation(grid):
    new_grid = [[0]*cols for _ in range(rows)]
    for y in range(rows):
        for x in range(cols):
            neighbors = count_neighbors(grid, x, y)
            if grid[y][x] == 1 and neighbors in (2, 3):
                new_grid[y][x] = 1
            elif grid[y][x] == 0 and neighbors == 3:
                new_grid[y][x] = 1
    return new_grid

# ------------- Display Loop -------------
grid = random_grid()

image = Image.new("1", (width, height))
draw = ImageDraw.Draw(image)

while True:
    # Draw the current grid
    draw.rectangle((0, 0, width, height), outline=0, fill=0)
    for y in range(rows):
        for x in range(cols):
            if grid[y][x]:
                draw.point((x, y), fill=255)

    # Update OLED
    disp.image(image)
    disp.show()

    # Compute next generation
    grid = next_generation(grid)

    # Delay for visibility (tweak as needed)
    time.sleep(0.1)
