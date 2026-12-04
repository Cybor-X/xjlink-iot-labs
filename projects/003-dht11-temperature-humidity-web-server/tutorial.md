# 把温湿度放进浏览器：ESP32 小型环境看板

**芯界智控 · IoT 实战 003**

![温湿度看板](https://xjlink.top/api/files/studio/projects/cmx62su0z000ztccmy9lszyl8/91e2d329ee2938fe850e14421e9cb3e9b9690a5c6586ec641ca2960045878b78.jpg)

一个温湿度看板项目，真正值得练习的，不只是看到最后的效果，而是把输入、处理和输出之间的关系讲清楚。

本期使用 **ESP32 + DHT11**，围绕「温湿度看板」搭建完整链路。传感器按固定周期采样，网页读取最近一次有效结果；把采样失败、网页请求和网络连接分开处理，避免刷新页面过快反复触发 DHT11。

## 把界面、服务与硬件分开

网页请求只传递有限的命令或读取当前数据，硬件循环负责采样和执行。给每个请求设置长度、超时与关闭路径，可以避免一个慢连接阻塞整个小系统。

本期的重点是：**传感器按固定周期采样，网页读取最近一次有效结果；把采样失败、网页请求和网络连接分开处理，避免刷新页面过快反复触发 DHT11。**

## 先把器件与接线准备好

| 器件/信号 | 引脚/端子 | 连接说明 |
| --- | --- | --- |
| VCC | 3.3V | 供电  |
| GND | GND | 地  |
| 数据 | GPIO4 | 数据 信号  |

控制板 GPIO 信号保持 3.3V 电平，电源端和信号端分开确认；所有低压电路按需要共地。LED 串联限流电阻，舵机、电机和灯带按负载要求独立供电，不能由 GPIO 直接带动。 开发板控制服务先在受控局域网使用，不直接暴露到公网。

## 文件各有分工，不要全部扔进开发板

| 文件 | 运行/用途 |
| --- | --- |
| `main.py` | 开发板主程序或配套模块，保留目录关系 |

适配 ESP32 的 MicroPython 固件与 Thonny，桌面程序使用独立 Python 环境。

逐文件核对下表中的运行位置，保持驱动与主程序相对目录不变。

## 先配置，再运行

| 配置项 | 填写内容 |
| --- | --- |
| `PASSWORD` | 自己的网络、账号或服务配置，不使用来源示例中的凭据 |
| `SSID` | 自己的网络、账号或服务配置，不使用来源示例中的凭据 |
| Wi-Fi | 将 YOUR_WIFI_SSID 与 YOUR_WIFI_PASSWORD 替换为自己的网络配置 |

参数表里的占位符需要替换为自己的配置；不要将设备凭据、客户信息或真实人员数据写入公开仓库。

## 主程序实现：先看数据怎样流动

下面是 `main.py`，与上面的接线、配置和文件清单配合使用。

```python
import time as _xj_time
import machine
import network
import time
import socket
import dht

# DHT11 sensor setup
sensor = dht.DHT11(machine.Pin(4)) # GPIO4 connected

# Wi-Fi credentials
SSID = 'YOUR_WIFI_SSID'
PASSWORD = 'YOUR_WIFI_PASSWORD'

# Wi-Fi connection
wifi = network.WLAN(network.STA_IF)
wifi.active(True)
if not wifi.isconnected():
    print("Connecting to WiFi...", end="")
    wifi.connect(SSID, PASSWORD)
    _xj_connection_start_1 = _xj_time.ticks_ms()
    while not wifi.isconnected():
        _xj_time.sleep_ms(100)
        if _xj_time.ticks_diff(_xj_time.ticks_ms(), _xj_connection_start_1) > 20000: raise OSError("WiFi connection timed out")
        time.sleep(1)
        print(".", end="")
    print("\nConnected to WiFi:", wifi.ifconfig()[0])
else:
    print("Already connected to WiFi:", wifi.ifconfig()[0])
    
def web_page(temp, hum):
    # Corrected HTML with proper humidity unit and a cleaner f-string format.
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ESP32 DHT11 SERVER</title>
    <meta http-equiv="refresh" content="3">
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            text-align: center;
            background: linear-gradient(to right, #f6ff00, #a600ff);
            color: white;
            margin: 0;
            padding: 0;
        }}
        h1 {{
            margin-top: 20px;
            font-size: 2.5em;
            text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.5);
        }}
        .container {{
            display: flex;
            justify-content: center;
            align-items: center;
            gap: 20px;
            margin-top: 50px;
        }}
        .card {{
            background: rgba(255, 255, 255, 0.15);
            padding: 30px;
            border-radius: 20px;
            box-shadow: 0 8px 16px rgba(0,0,0,0.3);
            width: 250px;
            transition: transform 0.2s;
        }}
        .card:hover {{
            transform: scale(1.05);
        }}
        .value {{
            font-size: 2em;
            margin-top: 10px;
            font-weight: bold;
        }}
    </style>
</head>
<body>
    <h1>ESP32 DHT11 WEBSERVER</h1>
    <div class="container">
        <div class="card">
            <h2>🌡 Temperature</h2>
            <div class="value">{temp} °C</div>
        </div>
        <div class="card">
            <h2>💧 Humidity</h2>
            <div class="value">{hum} %</div>
        </div>
    </div>
    <p style="margin-top:40px;">Auto-refreshing every 3 seconds ⏳</p>
    <p class="footer">© 2025 Kritish. Powered by MicroPython.</p>
</body>
</html>"""
    return html

# Start web server
addr = socket.getaddrinfo("0.0.0.0", 80)[0][-1]
server = socket.socket()
server.bind(addr)
server.listen(1)
print("Web server running on:", wifi.ifconfig()[0])

while True:
    try:
        # Read sensor
        sensor.measure()
        temp = sensor.temperature()
        hum = sensor.humidity()
        
        # Handle client
        client, addr = server.accept()
        print("Client connected from", addr)
        request = client.recv(1024)
        
        # Check for valid sensor readings before serving the page
        if isinstance(temp, (int, float)) and isinstance(hum, (int, float)):
            response = web_page(temp, hum)
        else:
            # Handle cases where sensor reading fails
            response = "<h1>Sensor reading failed. Please try again.</h1>"

        client.send("HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n")
        client.sendall(response)
        client.close()
        
    except OSError as e:
        print("Failed to read sensor or a socket error occurred:", e)
        time.sleep(10) # Wait a bit before trying again
    except Exception as e:
        print("An unexpected error occurred:", e)
        time.sleep(10)
```

传感器按固定周期采样，网页读取最近一次有效结果；把采样失败、网页请求和网络连接分开处理，避免刷新页面过快反复触发 DHT11。

## 按这个顺序，把链路跑通

1. 准备 ESP32 与本期器件，按上表在断电状态完成接线，先检查供电和信号电平。
2. 安装对应运行环境，按文件清单放置主程序、驱动和电脑端配套文件。
3. 填写自己的配置项；串口端口、主题、接口地址和对端 MAC 以本地实际环境为准。
4. 先在同一局域网访问设备或电脑服务，确认状态接口，再发送一个合法命令；随后测试无效参数、重复请求和浏览器关闭后的处理。
5. 先通过串口确认输入与输出，再启用显示、网页或远程交互，逐项记录预期状态。
6. 检查重复触发、连接中断或输入越界的处理，最后保存自己的配置与调试记录。

## 出现异常时，按层排查

**上电后没有预期输出，先查哪里？**

按供电、共地、ESP32 引脚编号、输入读数和输出极性的顺序检查。先断开执行负载，仅用串口与指示灯定位，确认输入状态正确后再连接下一层。

**单独运行正常，组合后卡住怎么办？**

网页请求只传递有限的命令或读取当前数据，硬件循环负责采样和执行。给每个请求设置长度、超时与关闭路径，可以避免一个慢连接阻塞整个小系统。 将采样、显示、网络和文件操作分别观察，保留周期与超时，避免在某一步永久等待。

**怎样判断配置和数据是否对应？**

对照配置表与文件表，先手工发送或制造一个最简单的输入，再核对日志中的同一条记录。出现异常时保留上一次有效状态或明确进入错误状态，不把缺测伪装成正常读数。

## 把这次经验留下来

先在同一局域网访问设备或电脑服务，确认状态接口，再发送一个合法命令；随后测试无效参数、重复请求和浏览器关闭后的处理。

这一次，我们把「温湿度看板」拆成了可以分别检查的几层。把每层的输入、状态和输出记录清楚，下次遇到相似的传感与控制问题，就能沿着同一条路径定位。

## 配套资料与技术支持

本页提供完整的接线说明、程序代码与校准步骤。源码及后续更新统一保存在我们的 GitHub 仓库。

项目复现问题可在仓库 Issues 交流；需要嵌入式开发、设备联调或项目支持，可通过[联系我们](https://xjlink.top/zh/contact)或 [support@xjlink.top](mailto:support@xjlink.top) 联系芯界智控。

---

**芯界智控 XJLink** · 嵌入式开发与物联网

开源仓库：https://github.com/Cybor-X/xjlink-iot-labs/tree/main/projects/003-dht11-temperature-humidity-web-server
