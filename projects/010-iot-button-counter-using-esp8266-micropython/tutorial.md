# 按一下只计一次：ESP8266 网页计数器

**芯界智控 · IoT 实战 010**

![按键计数](https://xjlink.top/api/files/studio/projects/cmx62t6vf002jtccm5hkzgz6c/67831230c97a200b5497f24433e813662a005ef0c4bcfbce738fbf77cea6307e.jpg)

一个按键计数项目，真正值得练习的，不只是看到最后的效果，而是把输入、处理和输出之间的关系讲清楚。

本期使用 **ESP8266 + 3 Push Buttons**，围绕「按键计数」搭建完整链路。增加、减少和清零分别使用边沿检测与去抖；网页显示同一份计数状态，不能让浏览器连接等待阻塞按键扫描。

## 一次动作，只产生一次事件

机械按键、触摸和矩阵扫描得到的是不断变化的电平。真正的操作事件来自状态边沿，去抖负责过滤短暂变化，状态机决定一次有效操作之后发生什么。

本期的重点是：**增加、减少和清零分别使用边沿检测与去抖；网页显示同一份计数状态，不能让浏览器连接等待阻塞按键扫描。**

## 先把器件与接线准备好

| 器件/信号 | 引脚/端子 | 连接说明 |
| --- | --- | --- |
| Increment 按键 | D5 (GPIO14) | 一端 to GND  |
| Decrement 按键 | D6 (GPIO12) | 一端 to GND  |
| Reset 按键 | D1 (GPIO5) | 一端 to GND  |

控制板 GPIO 信号保持 3.3V 电平，电源端和信号端分开确认；所有低压电路按需要共地。LED 串联限流电阻，舵机、电机和灯带按负载要求独立供电，不能由 GPIO 直接带动。 ESP8266 芯片 ADC 与具体开发板 A0 的可用量程不同，模拟输入前先核对板载分压。

## 文件各有分工，不要全部扔进开发板

| 文件 | 运行/用途 |
| --- | --- |
| `main.py` | 开发板主程序或配套模块，保留目录关系 |

适配 ESP8266 的 MicroPython 固件与 Thonny，桌面程序使用独立 Python 环境。

逐文件核对下表中的运行位置，保持驱动与主程序相对目录不变。

## 先配置，再运行

| 配置项 | 填写内容 |
| --- | --- |
| `PASSWORD` | 自己的网络、账号或服务配置，不使用来源示例中的凭据 |
| `SSID` | 自己的网络、账号或服务配置，不使用来源示例中的凭据 |
| Wi-Fi | 将 YOUR_WIFI_SSID 与 YOUR_WIFI_PASSWORD 替换为自己的网络配置 |

参数表里的占位符需要替换为自己的配置；不要将设备凭据、客户信息或真实人员数据写入公开仓库。

## 关键实现节选：先看数据怎样流动

下面是 `main.py` 的关键部分，完整程序与配套模块统一在本项目源码目录维护。

```python
import machine

import network

import time

import socket

def connect_wifi(ssid, password):
    station = network.WLAN(network.STA_IF)
    station.active(True)
    if not station.isconnected():
        print("Connecting to WiFi...", end="")
        station.connect(ssid, password)
        max_wait = 20
        while max_wait > 0 and not station.isconnected():
            print(".", end="")
            time.sleep(0.5)
            max_wait -= 1
    
    if station.isconnected():
        ip_info = station.ifconfig()
        print("\nConnected! IP:", ip_info[0])
        return ip_info[0]
    else:
        print("\nCould not connect to WiFi.")
        return None

def web_page():
    # NO <meta refresh> TAG! The update is handled by the JavaScript below.
    html = """\
HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n
<!DOCTYPE html>
<html>
<head>
<title>ESP8266 Dynamic Counter</title>
<style>
    body { background-color:#111; color:#00ffaa; text-align:center; font-family:Arial, sans-serif; }
    h1 { font-size: 2.5em; }
    .value { font-size:60px; font-weight: bold; }
    .hint { color: #777; margin-top: 20px; }
</style>
<script>
    // AJAX Function to dynamically update the counter
    function updateCounter() {
        var xhr = new XMLHttpRequest();
        xhr.onreadystatechange = function() {
            if (this.readyState == 4 && this.status == 200) {
                // Update the counter display with the received plain text
                document.getElementById("counter-display").innerHTML = this.responseText;
            }
        };
        // Request the raw count data from the /count URL
        xhr.open("GET", "/count", true);
        xhr.send();
    }
    // Call the updateCounter function every 500 milliseconds (0.5 seconds)
    // This provides a smooth update when a button is pressed.
    setInterval(updateCounter, 500); 
</script>
</head>
<body>
<h1>IoT Button Counter</h1>
<h2>Current Count:</h2>
<div class="value" id="counter-display">...loading...</div>
<p class="hint">Updates automatically every 0.5s when buttons change the value.</p>
<hr>
<p>Increment: Pin 14 | Decrement: Pin 12 | Reset: Pin 5</p>
</body>
</html>
"""
    return html
```

增加、减少和清零分别使用边沿检测与去抖；网页显示同一份计数状态，不能让浏览器连接等待阻塞按键扫描。

## 按这个顺序，把链路跑通

1. 准备 ESP8266 与本期器件，按上表在断电状态完成接线，先检查供电和信号电平。
2. 安装对应运行环境，按文件清单放置主程序、驱动和电脑端配套文件。
3. 填写自己的配置项；串口端口、主题、接口地址和对端 MAC 以本地实际环境为准。
4. 先短按、长按、快速连按，再测试松开和重新按下；每次记录输入状态与业务计数，确认长按不会变成多次事件。
5. 先通过串口确认输入与输出，再启用显示、网页或远程交互，逐项记录预期状态。
6. 检查重复触发、连接中断或输入越界的处理，最后保存自己的配置与调试记录。

## 出现异常时，按层排查

**上电后没有预期输出，先查哪里？**

按供电、共地、ESP8266 引脚编号、输入读数和输出极性的顺序检查。先断开执行负载，仅用串口与指示灯定位，确认输入状态正确后再连接下一层。

**单独运行正常，组合后卡住怎么办？**

机械按键、触摸和矩阵扫描得到的是不断变化的电平。真正的操作事件来自状态边沿，去抖负责过滤短暂变化，状态机决定一次有效操作之后发生什么。 将采样、显示、网络和文件操作分别观察，保留周期与超时，避免在某一步永久等待。

**怎样判断配置和数据是否对应？**

对照配置表与文件表，先手工发送或制造一个最简单的输入，再核对日志中的同一条记录。出现异常时保留上一次有效状态或明确进入错误状态，不把缺测伪装成正常读数。

## 把这次经验留下来

先短按、长按、快速连按，再测试松开和重新按下；每次记录输入状态与业务计数，确认长按不会变成多次事件。

这一次，我们把「按键计数」拆成了可以分别检查的几层。把每层的输入、状态和输出记录清楚，下次遇到相似的传感与控制问题，就能沿着同一条路径定位。

## 配套资料与技术支持

本页提供完整的接线说明、程序代码与校准步骤。源码及后续更新统一保存在我们的 GitHub 仓库。

项目复现问题可在仓库 Issues 交流；需要嵌入式开发、设备联调或项目支持，可通过[联系我们](https://xjlink.top/zh/contact)或 [support@xjlink.top](mailto:support@xjlink.top) 联系芯界智控。

---

**芯界智控 XJLink** · 嵌入式开发与物联网

开源仓库：https://github.com/Cybor-X/xjlink-iot-labs/tree/main/projects/010-iot-button-counter-using-esp8266-micropython
