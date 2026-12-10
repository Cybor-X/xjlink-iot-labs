# 断网也能走时：DS3231 实时时钟入门

**芯界智控 · IoT 实战 009**

![断网时钟](https://xjlink.top/api/files/studio/projects/cmx62sru9000dtccmo3d7zs4c/b46e796cfd0c7e6c5fc3d01740c5ba52fbe946da40d516e69299d66c9210639a.jpg)

一个断网时钟项目，真正值得练习的，不只是看到最后的效果，而是把输入、处理和输出之间的关系讲清楚。

本期使用 **ESP8266 + DS3231 RTC**，围绕「断网时钟」搭建完整链路。设置时间与日常读取分开，避免每次上电都用未同步的系统时间覆盖 RTC；检查日期、星期和电池保持，让串口输出成为稳定的时间基准。

## 走时与对时，各有节拍

时钟状态和屏幕刷新分开维护。网络或卫星提供时间基准，显示层负责时区和格式；对时不必与秒刷新同频，断网后仍能继续展示本地时间状态。

本期的重点是：**设置时间与日常读取分开，避免每次上电都用未同步的系统时间覆盖 RTC；检查日期、星期和电池保持，让串口输出成为稳定的时间基准。**

## 先把器件与接线准备好

| 器件/信号 | 引脚/端子 | 连接说明 |
| --- | --- | --- |
| 对应模块 / 器件 | VCC | 3.3V  |
| 对应模块 / 器件 | GND | GND  |
| 对应模块 / 器件 | SDA | GPIO4  |
| 对应模块 / 器件 | SCL | GPIO5  |

控制板 GPIO 信号保持 3.3V 电平，电源端和信号端分开确认；所有低压电路按需要共地。LED 串联限流电阻，舵机、电机和灯带按负载要求独立供电，不能由 GPIO 直接带动。 ESP8266 芯片 ADC 与具体开发板 A0 的可用量程不同，模拟输入前先核对板载分压。

## 文件各有分工，不要全部扔进开发板

| 文件 | 运行/用途 |
| --- | --- |
| `main.py` | 开发板主程序或配套模块，保留目录关系 |
| `urtc.py` | 开发板主程序或配套模块，保留目录关系 |

适配 ESP8266 的 MicroPython 固件与 Thonny，桌面程序使用独立 Python 环境。

逐文件核对下表中的运行位置，保持驱动与主程序相对目录不变。

## 先配置，再运行

| 配置项 | 填写内容 |
| --- | --- |
| 引脚与参数 | 对照接线表核对；阈值与范围用本地输入确定 |

参数表里的占位符需要替换为自己的配置；不要将设备凭据、客户信息或真实人员数据写入公开仓库。

## 主程序实现：先看数据怎样流动

下面是 `main.py`，与上面的接线、配置和文件清单配合使用。

```python
# ============================================================
# 🕒 Basic RTC Clock (Serial Monitor Display)
# Board: ESP8266 | Module: DS3231 | Language: MicroPython
# Author: Kritish Mohapatra
# Description:
# Reads real-time date, time, and temperature from DS3231 RTC
# and displays it on the Serial Monitor every second.
# ============================================================

from machine import I2C, Pin
import time
import urtc

# ------------------------------------------------------------
# Initialize I2C communication
# For ESP8266:
#   SCL -> D1 (GPIO5)
#   SDA -> D2 (GPIO4)
# ------------------------------------------------------------
i2c = I2C(scl=Pin(5), sda=Pin(4))
rtc = urtc.DS3231(i2c)  # Create RTC object

# List of day names for readable display
DAYS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']

# ------------------------------------------------------------
# Sync RTC with system time (so RTC starts with correct time)
# You can also manually set RTC using:
# rtc.datetime((2025, 11, 2, 0, 22, 30, 0, 0))
# ------------------------------------------------------------
current_tuple = time.localtime()  # Get local system time
rtc.datetime(urtc.seconds2tuple(time.mktime(current_tuple)))  # Convert and set to RTC

# Confirmation message
print("\n✅ RTC Initialized Successfully!")
print("Displaying current Date, Time & Temperature:\n")

# ------------------------------------------------------------
# Main Loop: Display time and temperature every second
# ------------------------------------------------------------
while True:
    # Read date & time from RTC
    dt = rtc.datetime()

    # Read internal temperature from DS3231
    temp = rtc.get_temperature()

    # Format the output in readable form
    formatted_time = (
        f"{DAYS[dt.weekday]}, "
        f"{dt.year:04d}-{dt.month:02d}-{dt.day:02d}  "
        f"{dt.hour:02d}:{dt.minute:02d}:{dt.second:02d}"
    )

    # Display formatted data on Serial Monitor
    print("--------------------------------------------------")
    print(f"📅 Date & Time : {formatted_time}")
    print(f"🌡️  Temperature : {temp:.2f} °C")
    print("--------------------------------------------------\n")

    # Wait 1 second before next update
    time.sleep(1)
```

设置时间与日常读取分开，避免每次上电都用未同步的系统时间覆盖 RTC；检查日期、星期和电池保持，让串口输出成为稳定的时间基准。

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

这一次，我们把「断网时钟」拆成了可以分别检查的几层。把每层的输入、状态和输出记录清楚，下次遇到相似的传感与控制问题，就能沿着同一条路径定位。

## 配套资料与技术支持

本页提供完整的接线说明、程序代码与校准步骤。源码及后续更新统一保存在我们的 GitHub 仓库。

项目复现问题可在仓库 Issues 交流；需要嵌入式开发、设备联调或项目支持，可通过[联系我们](https://xjlink.top/zh/contact)或 [support@xjlink.top](mailto:support@xjlink.top) 联系芯界智控。

---

**芯界智控 XJLink** · 嵌入式开发与物联网

开源仓库：https://github.com/Cybor-X/xjlink-iot-labs/tree/main/projects/009-basic-rtc-clock-serial-monitor-display
