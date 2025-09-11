from timeit import default_timer as timer
from datetime import datetime, timezone
from PIL import Image, ImageDraw, ImageFont
from board import SCL, SDA, D4
from zoneinfo import ZoneInfo
import time
import subprocess
import busio
import adafruit_ssd1305

# ------------- Set up OLED ------------- 
width = 128
height = 32
size = 9
i2c = busio.I2C(SCL, SDA)
disp = adafruit_ssd1305.SSD1305_I2C(width, height, i2c)

# Clear display.
disp.fill(0)
disp.show()

image = Image.new("1", (width, height))
draw = ImageDraw.Draw(image)
font = ImageFont.truetype(font="DejaVuSansMono", size=size)
# ---------------------------------------

spots = {
  "London": ZoneInfo("Europe/London"),
  "New_York": ZoneInfo("America/New_York"),
  "Oakland": ZoneInfo("America/Los_Angeles")
}

def get_wttr():
  wttr = subprocess.check_output(['curl', f'wttr.in/{{{",".join(spots.keys())}}}?format=%l:+%t+|']).decode("utf-8")
  return wttr

t0 = timer()
wttr = get_wttr()
while True:
  times = [datetime.now(tz=z).strftime('%I:%M%p') for z in spots.values()]
  temps = wttr.split('|')
  lines = [' '.join(pair) for pair in zip(times, temps)]

  draw.rectangle((0, 0, width, height), outline=0, fill=0)
  for idx, line in enumerate(lines):
    draw.text((0, idx * size), line, font=font, fill=255)

  disp.image(image)
  disp.show()
  time.sleep(1)

  t1 = timer()
  if (t1 - t0 > 300): # if it's been more than five minutes
      wttr = get_wttr()
      t0 = timer()
