# XJLink light-controlled LED example for classic ESP32.
# ADC34: LDR divider input. GPIO23: external LED via 220 ohm resistor.
# Starting thresholds only; calibrate them for your own light conditions.
from machine import ADC, Pin
from time import sleep_ms, ticks_ms, ticks_diff

LDR_PIN = 34
LED_PIN = 23
DARK_ON = 1200
BRIGHT_OFF = 1800

if not 0 <= DARK_ON < BRIGHT_OFF <= 4095:
    raise ValueError("Require 0 <= DARK_ON < BRIGHT_OFF <= 4095")

sensor = ADC(Pin(LDR_PIN))
sensor.atten(ADC.ATTN_11DB)
sensor.width(ADC.WIDTH_12BIT)
led = Pin(LED_PIN, Pin.OUT, value=0)

filtered = sensor.read()
is_on = False
last_log = ticks_ms()

try:
    while True:
        raw = sensor.read()
        # Exponential smoothing: 75% previous value + 25% new reading.
        filtered = (3 * filtered + raw) // 4

        # Hysteresis: keep the previous state inside the middle band.
        if not is_on and filtered <= DARK_ON:
            is_on = True
        elif is_on and filtered >= BRIGHT_OFF:
            is_on = False

        led.value(1 if is_on else 0)
        now = ticks_ms()
        if ticks_diff(now, last_log) >= 1000:
            print("raw={} filtered={} LED={}".format(
                raw, filtered, "ON" if is_on else "OFF"))
            last_log = now
        sleep_ms(100)
except KeyboardInterrupt:
    pass
finally:
    led.off()
