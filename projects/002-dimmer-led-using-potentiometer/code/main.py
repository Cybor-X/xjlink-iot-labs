# XJLink: classic ESP32 potentiometer dimmer.
from machine import ADC, Pin, PWM
from time import sleep_ms

pot = ADC(Pin(34))
pot.atten(ADC.ATTN_11DB)
pot.width(ADC.WIDTH_12BIT)
led = PWM(Pin(23), freq=1000, duty=0)
filtered = pot.read()
try:
    while True:
        raw = pot.read()
        filtered = (3 * filtered + raw) // 4
        duty = max(0, min(1023, filtered * 1023 // 4095))
        led.duty(duty)
        print('raw={} filtered={} duty={}'.format(raw, filtered, duty))
        sleep_ms(100)
finally:
    led.duty(0)
    led.deinit()
