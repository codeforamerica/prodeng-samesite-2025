import time
import subprocess
from board import SCL, SDA, D4
import busio
from PIL import Image, ImageDraw, ImageFont
import adafruit_ssd1305

# ------------- Set up OLED ------------- 
width = 128
height = 32
size = 10
i2c = busio.I2C(SCL, SDA)
disp = adafruit_ssd1305.SSD1305_I2C(width, height, i2c)

disp.fill(0)
disp.show()

image = Image.new("1", (width, height))
draw = ImageDraw.Draw(image)
font = ImageFont.truetype(font="DejaVuSansMono", size=size)
# ---------------------------------------

while True:
  stamp = subprocess.check_output("date +'%T'", shell=True).decode("utf-8")
  ip = subprocess.check_output("hostname -I | awk '{print $1}'", shell=True).decode("utf-8")
  cpu = subprocess.check_output("top -bn1 | grep load | awk '{printf \"CPU Load: %.2f\", $(NF-2)}'", shell=True).decode("utf-8")
  mem = subprocess.check_output("free -m | awk 'NR==2{printf \"Mem: %s/%sMB %.2f%%\", $3,$2,$3*100/$2 }'", shell=True).decode("utf-8")

  draw.rectangle((0, 0, width, height), outline=0, fill=0)
  for idx, line in enumerate([ip ,cpu, mem, stamp]):
    draw.text((0, -3 + idx * size * 0.8), line, font=font, fill=255)

  disp.image(image)
  disp.show()
  time.sleep(1)
