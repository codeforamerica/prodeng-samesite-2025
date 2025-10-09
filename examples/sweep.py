from board import SCL, SDA, D4
import busio
import time
from PIL import Image, ImageDraw, ImageFont
import adafruit_ssd1305

# ------------- Set up OLED -------------
width = 128
height = 32
size = 10
i2c = busio.I2C(SCL, SDA)
disp = adafruit_ssd1305.SSD1305_I2C(width, height, i2c)

# Clear display.
disp.fill(0)
disp.show()

sweep_offset = 20
sweep_width = 10
line_offset = 2

image = Image.new("1", (width, height))
draw = ImageDraw.Draw(image)

num_sweeps = (width + sweep_width * 2) // (sweep_width + sweep_offset)

x_offset = 0

while True:
  draw.rectangle((0, 0, width, height), 0, 0)
  for y in range(height):
    for sweep_i in range(num_sweeps):
      x_start = (x_offset * y * 0.2 - y + (sweep_width + sweep_offset) * sweep_i) % (width + sweep_width * 2) - sweep_width
      x_end = x_start + sweep_width
      draw.line([(x_start, y), (x_end, y)], 1, 1)
  disp.image(image)
  disp.show()
  x_offset += 1
