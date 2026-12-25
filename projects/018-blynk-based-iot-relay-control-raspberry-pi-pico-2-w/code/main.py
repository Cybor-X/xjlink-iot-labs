'''Copyright (c) 2025 Kritish Mohapatra'''
import time as _xj_time

import network
from machine import Pin
import BlynkLib
from time import sleep

# -------- WIFI DETAILS --------
wifissid = 'YOUR_WIFI_SSID' # Your Wi-Fi SSID
wifipass = 'YOUR_WIFI_PASSWORD' # Your Wi-Fi password

# Blynk Authorization Token (replace with your Blynk app's token)
auth = 'YOUR_AUTH'
# -------- RELAY / LED --------
relay = Pin(15, Pin.OUT, value=1)   # GP15 (Best for Pico 2 W)
relay.value(1)             # OFF (Active LOW)

# -------- WIFI CONNECT --------
sta_if = network.WLAN(network.STA_IF)
sta_if.active(True)
sta_if.connect(wifissid, wifipass)

_xj_connection_start_1 = _xj_time.ticks_ms()
while not sta_if.isconnected():
    _xj_time.sleep_ms(100)
    if _xj_time.ticks_diff(_xj_time.ticks_ms(), _xj_connection_start_1) > 20000: raise OSError("WiFi connection timed out")
    sleep(1)

print("WiFi Connected:", sta_if.ifconfig())

# -------- BLYNK INIT --------
blynk = BlynkLib.Blynk(auth, insecure=True)

# -------- VIRTUAL PIN V1 --------
@blynk.on("V1")
def v1_handler(value):
    try:
        relay.value(not int(value[0]))
        print("Relay State:", value[0])
    except:
        print("Invalid data")

# -------- MAIN LOOP --------
while True:
    blynk.run()

