from machine import Pin, I2C
from ssd1306 import SSD1306_I2C

WIDTH = 128
HEIGHT = 64

# I2C0 روی پین‌های GP0 (SDA) و GP1 (SCL)
i2c = I2C(0, scl=Pin(1), sda=Pin(0), freq=200000)

oled = SSD1306_I2C(WIDTH, HEIGHT, i2c)

oled.fill(0)
oled.text("mehrpajhuhan", 0, 20)
oled.text("    Academi", 0, 28)
oled.show()
