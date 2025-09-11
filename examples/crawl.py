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

# Clear display.
disp.fill(0)
disp.show()

image = Image.new("1", (width, height))
draw = ImageDraw.Draw(image)
font = ImageFont.truetype(font="DejaVuSansMono", size=size)
# ---------------------------------------

lines = """
It is a period of
civil war. Rebel
spaceships, striking
from a hidden base,
have won their first
victory against the
evil Galactic Empire.
""".split('\n')

for y in range(height + size * len(lines)):
    draw.rectangle((0, 0, width, height), outline=0, fill=0)
    for idx, line in enumerate(lines):
        draw.text((0, (height-y) + (idx * size)), line, font=font, fill=255)
    disp.image(image)
    disp.show()
