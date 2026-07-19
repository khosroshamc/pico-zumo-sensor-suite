from machine import I2C, Pin
from ssd1306 import SSD1306_I2C

WIDTH = 128
HEIGHT = 64

# I2C0 روی پین‌های GP16 (SDA) و GP17 (SCL)
i2c = I2C(0, scl=Pin(17), sda=Pin(16), freq=400000)

oled = SSD1306_I2C(WIDTH, HEIGHT, i2c)

oled.fill(0)
oled.text("hello world", 0, 0)
oled.show()
