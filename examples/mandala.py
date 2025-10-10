from board import SCL, SDA, D4
import busio
import time
import math
from random import gauss, randint, random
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

class Trail:
  def __init__(self):
    self.pos = (randint(2, 10), randint(2, 10))
    self.heading = normalize((random() * 2 - 1, random() * 2 - 1))
    self.rotation = 0
    self.symmetry = randint(2, 12)

  def update(self):
    self.pos = translate(self.pos, self.heading)
    self.heading = rotate(self.heading, self.rotation)
    self.rotation += gauss(0, 0.01)

def translate(v_a, v_b):
  return (v_a[0] + v_b[0], v_a[1] + v_b[1])

def rotate(v, theta):
  cos_theta = math.cos(theta)
  sin_theta = math.sin(theta)
  return (v[0] * cos_theta - v[1] * sin_theta, v[1] * cos_theta + v[0] * sin_theta)

def magnitude(v):
  return math.sqrt(math.pow(v[0], 2) + math.pow(v[1], 2))

def scale(v, s):
  return (v[0] * s, v[1] * s)

def normalize(v):
  return scale(v, 1 / magnitude(v))

origin = (width // 2, height // 2)
mandala_length = 100

while True:
  draw.rectangle((0, 0, width, height), 0, 0)
  trails = [Trail(), Trail(), Trail()]
  for i in range(mandala_length):
    # draw
    for trail in trails:
      theta = 2 * math.pi / trail.symmetry
      for rot_i in range(trail.symmetry):
        rotated_pos = rotate(trail.pos, theta * rot_i)
        draw.point(translate(rotated_pos, origin), 1)
    disp.image(image)
    disp.show()

    # move
    for trail in trails:
      trail.update()
