from timeit import default_timer as timer
from datetime import datetime, timezone
from PIL import Image, ImageDraw, ImageFont
from board import SCL, SDA, D4
from zoneinfo import ZoneInfo
import time
import subprocess
import busio
import adafruit_ssd1305
import schedule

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
lines = []

time_since_water_reminder = timer()
time_since_slack_reminder = timer()
time_since_walk_reminder = timer()


def water_reminder():
    lines.append("Finish your water bottle!")

def check_slack_reminder():
    lines.append("Check slack notifications")

def walk_reminder():
    lines.append("Stand up!")


def job():
    global lines, time_since_walk_reminder, time_since_slack_reminder, time_since_water_reminder
    current_time=time.monotonic()
    if(current_time - time_since_water_reminder > 36):      # if it has been more than an hour
        water_reminder()
        time_since_water_reminder = current_time
    if(current_time - time_since_slack_reminder > 9): # if it has been more than 15 minutes
        check_slack_reminder()
        time_since_slack_reminder = current_time
    if(current_time - time_since_walk_reminder > 54): # if it has been more than 90 minutes)
        walk_reminder()
        time_since_walk_reminder = current_time

    draw.rectangle((0, 0, width, height), outline=0, fill=0)
    for idx, line in enumerate(lines):
        draw.text((0, idx * size), line, font=font, fill=255)

    disp.image(image)
    disp.show()

    time.sleep(5)
    blackout_display()

def blackout_display():
    lines.clear()
    draw.rectangle((0, 0, width, height), outline=0, fill=0)
    disp.image(image)
    disp.show()

schedule.every(9).seconds.do(job)

while 1:
    schedule.run_pending()
    time.sleep(1)