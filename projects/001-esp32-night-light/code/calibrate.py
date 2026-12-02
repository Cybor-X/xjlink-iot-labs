# Run separately from main.py. Compare bright and shaded readings.
from machine import ADC, Pin
from time import sleep_ms

sensor = ADC(Pin(34))
sensor.atten(ADC.ATTN_11DB)
sensor.width(ADC.WIDTH_12BIT)

while True:
    readings = []
    for _ in range(20):
        readings.append(sensor.read())
        sleep_ms(100)
    print("min={} max={} average={}".format(
        min(readings), max(readings), sum(readings) // len(readings)))
