from board import SCL, SDA, D4
import busio
import time
from random import randrange, randint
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
image = Image.new("1", (width, height))
draw = ImageDraw.Draw(image)

drops = []
num_drops = 10
max_radius = 20

while True:

  num_drops_to_add = randrange(0, num_drops)
  for drop_to_add_i in range(num_drops_to_add):
    pos = (randrange(0, width), randrange(0, height))
    radius = 1
    fill = randint(0, 1)
    outline = randint(0, 1)
    drops.append((pos, radius, fill, outline))

  for pos, rad, fill, outline in drops:
    draw.circle(pos, rad, fill, outline)
  disp.image(image)
  disp.show()

  drops = [(pos, rad+1, fill, outline) for (pos, rad, fill, outline) in drops if rad < max_radius]
  print(len(drops))
