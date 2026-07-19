from machine import I2C, Pin
from ssd1306 import SSD1306_I2C
import utime as time
from dht import DHT11

WIDTH = 128
HEIGHT = 64

i2c = I2C(0, scl=Pin(17), sda=Pin(16), freq=800000)
oled = SSD1306_I2C(WIDTH, HEIGHT, i2c)

dataPin = 15
myPin = Pin(dataPin, Pin.OUT)
sensor = DHT11(myPin)

while True:
    try:
        sensor.measure()
        tempC = sensor.temperature()
        hum = sensor.humidity()
        print("temperature =", tempC, " Humidity =", hum)

        oled.fill(0)
        oled.text("temp = ", 0, 0)
        oled.text(str(tempC), 60, 0)
        oled.text("Hum = ", 0, 20)
        oled.text(str(hum), 60, 20)
        oled.text("Mehpajhuhan", 0, 40)
        oled.show()
    except OSError as e:
        # سنسور DHT گاهی می‌تونه بخونیش رو خراب کنه (نویز/زمان‌بندی)؛
        # به‌جای کرش کل برنامه، فقط این خوندن رو رد کن و دوباره امتحان کن
        print("Sensor read error:", e)

    time.sleep(1)
