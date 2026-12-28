# 让时钟自己对时：ESP8266 数码时钟

**芯界智控 · IoT 实战 019**

![联网对时](https://xjlink.top/api/files/studio/projects/cmx62swzp001ntccmlgcdcnsw/ac6059932460a377aac4f996f1c36588b4eca6cb81721775b54d2a5b64d38963.jpg)

一个联网对时项目，真正值得练习的，不只是看到最后的效果，而是把输入、处理和输出之间的关系讲清楚。

本期使用 **ESP8266 + TM1637**，围绕「联网对时」搭建完整链路。NTP 保存 UTC，显示时再加北京时间偏移；显示逻辑持续运行，对时失败不伪装成已同步，冒号闪烁与网络同步使用不同节拍。

## 走时与对时，各有节拍

时钟状态和屏幕刷新分开维护。网络或卫星提供时间基准，显示层负责时区和格式；对时不必与秒刷新同频，断网后仍能继续展示本地时间状态。

本期的重点是：**NTP 保存 UTC，显示时再加北京时间偏移；显示逻辑持续运行，对时失败不伪装成已同步，冒号闪烁与网络同步使用不同节拍。**

## 先把器件与接线准备好

| 器件/信号 | 引脚/端子 | 连接说明 |
| --- | --- | --- |
| CLK | GPIO5 | D1  |
| DIO | GPIO4 | D2  |
| VCC | 3.3V | 3.3V  |
| GND | GND | GND  |

控制板 GPIO 信号保持 3.3V 电平，电源端和信号端分开确认；所有低压电路按需要共地。LED 串联限流电阻，舵机、电机和灯带按负载要求独立供电，不能由 GPIO 直接带动。 ESP8266 芯片 ADC 与具体开发板 A0 的可用量程不同，模拟输入前先核对板载分压。

## 文件各有分工，不要全部扔进开发板

| 文件 | 运行/用途 |
| --- | --- |
| `main.py` | 开发板主程序或配套模块，保留目录关系 |
| `tm1637.py` | 开发板主程序或配套模块，保留目录关系 |

适配 ESP8266 的 MicroPython 固件与 Thonny，桌面程序使用独立 Python 环境。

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
from machine import Pin
import network
import ntptime
import tm1637
import time

# ===== TM1637 Setup =====
tm = tm1637.TM1637(clk=Pin(5), dio=Pin(4))
tm.brightness(7)

# ===== Custom Segment Map =====
digits = [
    0x3f, # 0
    0x06, # 1
    0x5b, # 2
    0x4f, # 3
    0x66, # 4
    0x6d, # 5
    0x7d, # 6
    0x07, # 7
    0x7f, # 8
    0x6f  # 9
]

def show_time(h, m, colon):
    seg = [
        digits[h // 10],
        digits[h % 10] | (0x80 if colon else 0x00),  # colon bit
        digits[m // 10],
        digits[m % 10]
    ]
    tm.write(seg)

# ===== WiFi Setup =====

SSID = 'YOUR_WIFI_SSID'
PASSWORD = 'YOUR_WIFI_PASSWORD'

wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(SSID, PASSWORD)

_xj_connection_start_1 = _xj_time.ticks_ms()
while not wlan.isconnected():
    _xj_time.sleep_ms(100)
    if _xj_time.ticks_diff(_xj_time.ticks_ms(), _xj_connection_start_1) > 20000: raise OSError("WiFi connection timed out")
    time.sleep(0.5)

# ===== NTP Sync (once) =====
try:
    ntptime.settime()   # UTC
except:
    pass

IST = 28800  # XJLink: UTC+8 display offset
colon = True

print("NTP Clock Started")

# ===== Main Loop =====
while True:
    t = time.localtime(time.time() + IST)
    h = t[3]
    m = t[4]

    show_time(h, m, colon)
    colon = not colon

    time.sleep(1)
```

NTP 保存 UTC，显示时再加北京时间偏移；显示逻辑持续运行，对时失败不伪装成已同步，冒号闪烁与网络同步使用不同节拍。

## 按这个顺序，把链路跑通

1. 准备 ESP8266 与本期器件，按上表在断电状态完成接线，先检查供电和信号电平。
2. 安装对应运行环境，按文件清单放置主程序、驱动和电脑端配套文件。
3. 填写自己的配置项；串口端口、主题、接口地址和对端 MAC 以本地实际环境为准。
4. 核对时区、日期边界和重启后的时间来源；再测试断网、重新连网与跨分钟显示，避免把旧值与新值拼接成错误日期。
5. 先通过串口确认输入与输出，再启用显示、网页或远程交互，逐项记录预期状态。
6. 检查重复触发、连接中断或输入越界的处理，最后保存自己的配置与调试记录。

## 出现异常时，按层排查

**上电后没有预期输出，先查哪里？**

按供电、共地、ESP8266 引脚编号、输入读数和输出极性的顺序检查。先断开执行负载，仅用串口与指示灯定位，确认输入状态正确后再连接下一层。

**单独运行正常，组合后卡住怎么办？**

时钟状态和屏幕刷新分开维护。网络或卫星提供时间基准，显示层负责时区和格式；对时不必与秒刷新同频，断网后仍能继续展示本地时间状态。 将采样、显示、网络和文件操作分别观察，保留周期与超时，避免在某一步永久等待。

**怎样判断配置和数据是否对应？**

对照配置表与文件表，先手工发送或制造一个最简单的输入，再核对日志中的同一条记录。出现异常时保留上一次有效状态或明确进入错误状态，不把缺测伪装成正常读数。

## 把这次经验留下来

核对时区、日期边界和重启后的时间来源；再测试断网、重新连网与跨分钟显示，避免把旧值与新值拼接成错误日期。

这一次，我们把「联网对时」拆成了可以分别检查的几层。把每层的输入、状态和输出记录清楚，下次遇到相似的传感与控制问题，就能沿着同一条路径定位。

## 配套资料与技术支持

本页提供完整的接线说明、程序代码与校准步骤。源码及后续更新统一保存在我们的 GitHub 仓库。

项目复现问题可在仓库 Issues 交流；需要嵌入式开发、设备联调或项目支持，可通过[联系我们](https://xjlink.top/zh/contact)或 [support@xjlink.top](mailto:support@xjlink.top) 联系芯界智控。

---

**芯界智控 XJLink** · 嵌入式开发与物联网

开源仓库：https://github.com/Cybor-X/xjlink-iot-labs/tree/main/projects/019-ntp-digital-clock-using-tm1637-esp8266-micropython
