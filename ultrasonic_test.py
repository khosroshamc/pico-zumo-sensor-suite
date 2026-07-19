from machine import Pin, I2C
from ssd1306 import SSD1306_I2C
import utime

WIDTH = 128
HEIGHT = 64

i2c = I2C(0, scl=Pin(17), sda=Pin(16), freq=400000)
display = SSD1306_I2C(WIDTH, HEIGHT, i2c)

trigger = Pin(21, Pin.OUT)
echo = Pin(20, Pin.IN)


def ultra(timeout_us=30000):
    """
    فاصله رو بر حسب سانتی‌متر برمی‌گردونه.
    نکته‌ی اصلاح‌شده: در نسخه‌ی اصلی، حلقه‌های انتظار برای echo هیچ
    timeout‌ای نداشتن؛ اگه سنسور جواب نمی‌داد (قطع/خراب)، برنامه برای
    همیشه فریز می‌شد. حالا در صورت timeout مقدار None برمی‌گرده.
    """
    trigger.low()
    utime.sleep_us(2)
    trigger.high()
    utime.sleep_us(5)
    trigger.low()

    start_wait = utime.ticks_us()
    while echo.value() == 0:
        pulse_start = utime.ticks_us()
        if utime.ticks_diff(pulse_start, start_wait) > timeout_us:
            return None

    start_wait = utime.ticks_us()
    while echo.value() == 1:
        pulse_end = utime.ticks_us()
        if utime.ticks_diff(pulse_end, start_wait) > timeout_us:
            return None

    time_passed = utime.ticks_diff(pulse_end, pulse_start)
    distance = (time_passed * 0.0343) / 2
    return "{:.1f}".format(distance)


while True:
    result = ultra()
    text = (result + " cm") if result is not None else "no echo"
    print(text)

    display.fill(0)
    display.text(text, 0, 0)
    display.show()
    utime.sleep(1)
