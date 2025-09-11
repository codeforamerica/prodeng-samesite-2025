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

image = Image.new("1", (width, height))
draw = ImageDraw.Draw(image)
font = ImageFont.truetype(font="DejaVuSansMono", size=size)
# ---------------------------------------

draw.rectangle((0, 0, width, height), outline=0, fill=0)
draw.text((0, 0), "Hello, World!", font=font, fill=255)
disp.image(image)
disp.show()

time.sleep(2)

draw.rectangle((0, 0, width, height), outline=0, fill=0)
draw.text((0, 0), "bye", font=font, fill=255)
disp.image(image)
disp.show()

time.sleep(0.25)

disp.fill(0)
disp.show()
