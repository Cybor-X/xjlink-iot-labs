# 手机开关到硬件输出：Blynk 继电器实战

**芯界智控 · IoT 实战 018**

![手机控继电器](https://xjlink.top/api/files/studio/projects/cmx62ssla000ltccmoq9f65d5/d45381cbaf7fb2c5abd850936544ebd6acf1595606076c93325aa02db63b85d2.jpg)

一个手机控继电器项目，真正值得练习的，不只是看到最后的效果，而是把输入、处理和输出之间的关系讲清楚。

本期使用 **Raspberry Pi Pico 2 W + Relay Module**，围绕「手机控继电器」搭建完整链路。统一继电器为 GP15，修正示例代码与接线说明不一致；将有效电平、虚拟引脚 V1 与网络配置列清，重连后先保持安全输出。

## 先跑通本地，再接上平台

设备采样与平台交互分开安排，凭据仅由自己的配置提供。先通过串口看到本地结果，再对照虚拟引脚或云端字段逐项上传，网络异常时保留明确的本地状态。

本期的重点是：**统一继电器为 GP15，修正示例代码与接线说明不一致；将有效电平、虚拟引脚 V1 与网络配置列清，重连后先保持安全输出。**

## 先把器件与接线准备好

| 器件/信号 | 引脚/端子 | 连接说明 |
| --- | --- | --- |
| 继电器 | IN | GP15 低电平有效，上电关闭 |
| 继电器 | VCC / GND | 按模块额定低压供电并共地 输入信号兼容3.3V |

控制板 GPIO 信号保持 3.3V 电平，电源端和信号端分开确认；所有低压电路按需要共地。LED 串联限流电阻，舵机、电机和灯带按负载要求独立供电，不能由 GPIO 直接带动。 开发板控制服务先在受控局域网使用，不直接暴露到公网。

## 文件各有分工，不要全部扔进开发板

| 文件 | 运行/用途 |
| --- | --- |
| `main.py` | 开发板主程序或配套模块，保留目录关系 |
| `BlynkLib.py` | 开发板主程序或配套模块，保留目录关系 |

适配 Raspberry Pi Pico 2 W 的 MicroPython 固件与 Thonny，桌面程序使用独立 Python 环境。

逐文件核对下表中的运行位置，保持驱动与主程序相对目录不变。

## 先配置，再运行

| 配置项 | 填写内容 |
| --- | --- |
| `auth` | 自己的网络、账号或服务配置，不使用来源示例中的凭据 |
| `wifipass` | 自己的网络、账号或服务配置，不使用来源示例中的凭据 |
| `wifissid` | 自己的网络、账号或服务配置，不使用来源示例中的凭据 |
| Wi-Fi | 将 YOUR_WIFI_SSID 与 YOUR_WIFI_PASSWORD 替换为自己的网络配置 |

参数表里的占位符需要替换为自己的配置；不要将设备凭据、客户信息或真实人员数据写入公开仓库。

## 主程序实现：先看数据怎样流动

下面是 `main.py`，与上面的接线、配置和文件清单配合使用。

```python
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
```

统一继电器为 GP15，修正示例代码与接线说明不一致；将有效电平、虚拟引脚 V1 与网络配置列清，重连后先保持安全输出。

## 按这个顺序，把链路跑通

1. 准备 Raspberry Pi Pico 2 W 与本期器件，按上表在断电状态完成接线，先检查供电和信号电平。
2. 安装对应运行环境，按文件清单放置主程序、驱动和电脑端配套文件。
3. 填写自己的配置项；串口端口、主题、接口地址和对端 MAC 以本地实际环境为准。
4. 先完成本地输入输出，再填写自己的网络和平台配置；逐一核对数据字段、命令方向与返回状态，最后检查断网恢复和重复操作。
5. 先通过串口确认输入与输出，再启用显示、网页或远程交互，逐项记录预期状态。
6. 检查重复触发、连接中断或输入越界的处理，最后保存自己的配置与调试记录。

## 出现异常时，按层排查

**上电后没有预期输出，先查哪里？**

按供电、共地、Raspberry Pi Pico 2 W 引脚编号、输入读数和输出极性的顺序检查。先断开执行负载，仅用串口与指示灯定位，确认输入状态正确后再连接下一层。

**单独运行正常，组合后卡住怎么办？**

设备采样与平台交互分开安排，凭据仅由自己的配置提供。先通过串口看到本地结果，再对照虚拟引脚或云端字段逐项上传，网络异常时保留明确的本地状态。 将采样、显示、网络和文件操作分别观察，保留周期与超时，避免在某一步永久等待。

**怎样判断配置和数据是否对应？**

对照配置表与文件表，先手工发送或制造一个最简单的输入，再核对日志中的同一条记录。出现异常时保留上一次有效状态或明确进入错误状态，不把缺测伪装成正常读数。

## 把这次经验留下来

先完成本地输入输出，再填写自己的网络和平台配置；逐一核对数据字段、命令方向与返回状态，最后检查断网恢复和重复操作。

这一次，我们把「手机控继电器」拆成了可以分别检查的几层。把每层的输入、状态和输出记录清楚，下次遇到相似的传感与控制问题，就能沿着同一条路径定位。

## 配套资料与技术支持

本页提供完整的接线说明、程序代码与校准步骤。源码及后续更新统一保存在我们的 GitHub 仓库。

项目复现问题可在仓库 Issues 交流；需要嵌入式开发、设备联调或项目支持，可通过[联系我们](https://xjlink.top/zh/contact)或 [support@xjlink.top](mailto:support@xjlink.top) 联系芯界智控。

---

**芯界智控 XJLink** · 嵌入式开发与物联网

开源仓库：https://github.com/Cybor-X/xjlink-iot-labs/tree/main/projects/018-blynk-based-iot-relay-control-raspberry-pi-pico-2-w
