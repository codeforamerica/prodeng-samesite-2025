# Written by Marc / chatGPT
# Sign up for a free API key https://www.weatherapi.com/

import time
import requests
from board import SCL, SDA
import busio
from PIL import Image, ImageDraw, ImageFont
import adafruit_ssd1305

# -------------------------------
# OLED setup
# -------------------------------
width = 128
height = 32
font_size = 10

i2c = busio.I2C(SCL, SDA)
disp = adafruit_ssd1305.SSD1305_I2C(width, height, i2c)

# Clear display
disp.fill(0)
disp.show()

image = Image.new("1", (width, height))
draw = ImageDraw.Draw(image)
font = ImageFont.truetype("DejaVuSansMono.ttf", font_size)

# -------------------------------
# Weather config
# -------------------------------
API_KEY = "YOUR API KEY HERE" # Sign up for a free API key https://www.weatherapi.com/
FETCH_INTERVAL = 5 * 60  # fetch fresh data every 5 minutes
LOCATIONS = ["Austin,TX,US", "Hyde Park,NY,US", "Milan,IT"]
SCROLL_SPEED = 0.1       # smaller = slower scroll

# -------------------------------
# Fetch weather
# -------------------------------
def get_weather_data(location):
    url = f"http://api.weatherapi.com/v1/current.json?key={API_KEY}&q={location}&aqi=no"
    try:
        r = requests.get(url)
        r.raise_for_status()
        data = r.json()
        location_name = data['location']['name']
        region = data['location']['region']
        temp_f = data['current']['temp_f']
        condition = data['current']['condition']['text']
        return [
            f"{location_name}, {region}",
            f"{temp_f:.1f}°F",
            f"{condition}"
        ]
    except requests.exceptions.RequestException as e:
        print(f"Error fetching weather for {location}: {e}")
        return [f"Error fetching weather for {location}"]

# -------------------------------
# Scroll text like Star Wars crawl
# -------------------------------
def scroll_lines(lines):
    total_height = font_size * len(lines)
    for y_offset in range(height + total_height):
        draw.rectangle((0, 0, width, height), outline=0, fill=0)
        for idx, line in enumerate(lines):
            y = (height - y_offset) + (idx * font_size)
            draw.text((0, y), line, font=font, fill=255)
        disp.image(image)
        disp.show()
        time.sleep(SCROLL_SPEED)

# -------------------------------
# Main loop
# -------------------------------
try:
    last_fetch = 0
    weather_cache = {}

    while True:
        now = time.time()
        # Fetch fresh data if FETCH_INTERVAL has passed
        if now - last_fetch > FETCH_INTERVAL:
            weather_cache = {loc: get_weather_data(loc) for loc in LOCATIONS}
            last_fetch = now

        # Scroll each location one by one
        for loc in LOCATIONS:
            scroll_lines(weather_cache[loc])

except KeyboardInterrupt:
    disp.fill(0)
    disp.show()
    print("Display cleared")
