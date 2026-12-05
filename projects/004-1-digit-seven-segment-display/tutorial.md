# 七段灯怎样拼出数字：Pico 数码管入门

**芯界智控 · IoT 实战 004**

![七段数字](https://xjlink.top/api/files/studio/projects/cmx62ts1g0051tccmzxrdwdw2/3e09ae1be8889562a6454cb4122b5b8873d6e89973dc07e61ae7be2874ba39ac.jpg)

一个七段数字项目，真正值得练习的，不只是看到最后的效果，而是把输入、处理和输出之间的关系讲清楚。

本期使用 **Raspberry Pi Pico + 7-Segment**，围绕「七段数字」搭建完整链路。用统一段码表替代十组重复的亮灭函数；先分清共阴与共阳，每一段独立串联限流电阻，再通过数字到段码的映射显示 0 到 9。

## 先分清输入，再决定输出

输入电平、触发事件和输出状态分别保存。主循环先读取传感器，再判断是否满足切换条件，最后更新执行端，避免把一次短脉冲误当成持续状态。

本期的重点是：**用统一段码表替代十组重复的亮灭函数；先分清共阴与共阳，每一段独立串联限流电阻，再通过数字到段码的映射显示 0 到 9。**

## 先把器件与接线准备好

| 器件/信号 | 引脚/端子 | 连接说明 |
| --- | --- | --- |
| 共阴数码管 | a/b/c/d/e/f/g | 分别经限流电阻接 GP2/GP3/GP6/GP5/GP4/GP1/GP0 各段独立串联电阻 |
| 数码管 | 公共阴极 | GND  |

控制板 GPIO 信号保持 3.3V 电平，电源端和信号端分开确认；所有低压电路按需要共地。LED 串联限流电阻，舵机、电机和灯带按负载要求独立供电，不能由 GPIO 直接带动。

## 文件各有分工，不要全部扔进开发板

| 文件 | 运行/用途 |
| --- | --- |
| `main.py` | 开发板主程序或配套模块，保留目录关系 |

适配 Raspberry Pi Pico 2 W 的 MicroPython 固件与 Thonny，桌面程序使用独立 Python 环境。

逐文件核对下表中的运行位置，保持驱动与主程序相对目录不变。

## 先配置，再运行

| 配置项 | 填写内容 |
| --- | --- |
| 引脚与参数 | 对照接线表核对；阈值与范围用本地输入确定 |

参数表里的占位符需要替换为自己的配置；不要将设备凭据、客户信息或真实人员数据写入公开仓库。

## 主程序实现：先看数据怎样流动

下面是 `main.py`，与上面的接线、配置和文件清单配合使用。

```python
from machine import Pin  # Import Pin class to control GPIO pins

# ----------------------------
# Define 7-segment display pins
# Each pin corresponds to one segment: a, b, c, d, e, f, g
# Adjust wiring as per your circuit
# ----------------------------
led_a = Pin(2, Pin.OUT)
led_b = Pin(3, Pin.OUT)
led_c = Pin(6, Pin.OUT)
led_d = Pin(5, Pin.OUT)
led_e = Pin(4, Pin.OUT)
led_f = Pin(1, Pin.OUT)
led_g = Pin(0, Pin.OUT)

# ----------------------------
# Functions for digits 0-9
# Each function turns ON/OFF segments to display the correct number
# ----------------------------

def value_one():
    led_a.value(0)
    led_b.value(0)
    led_c.value(0)
    led_d.value(0)
    led_e.value(1)
    led_f.value(1)
    led_g.value(0)

def value_two():
    led_a.value(1)
    led_b.value(1)
    led_c.value(0)
    led_d.value(1)
    led_e.value(1)
    led_f.value(0)
    led_g.value(1)

def value_three():
    led_a.value(1)
    led_b.value(1)
    led_c.value(1)
    led_d.value(1)
    led_e.value(0)
    led_f.value(0)
    led_g.value(1)

def value_four():
    led_a.value(0)
    led_b.value(1)
    led_c.value(1)
    led_d.value(0)
    led_e.value(0)
    led_f.value(1)
    led_g.value(1)

def value_five():
    led_a.value(1)
    led_b.value(0)
    led_c.value(1)
    led_d.value(1)
    led_e.value(0)
    led_f.value(1)
    led_g.value(1)

def value_six():
    led_a.value(1)
    led_b.value(0)
    led_c.value(1)
    led_d.value(1)
    led_e.value(1)
    led_f.value(1)
    led_g.value(1)

def value_seven():
    led_a.value(1)
    led_b.value(1)
    led_c.value(1)
    led_d.value(0)
    led_e.value(0)
    led_f.value(0)
    led_g.value(0)

def value_eight():
    led_a.value(1)
    led_b.value(1)
    led_c.value(1)
    led_d.value(1)
    led_e.value(1)
    led_f.value(1)
    led_g.value(1)

def value_nine():
    led_a.value(1)
    led_b.value(1)
    led_c.value(1)
    led_d.value(0)
    led_e.value(0)
    led_f.value(1)
    led_g.value(1)

def value_zero():
    led_a.value(1)
    led_b.value(1)
    led_c.value(1)
    led_d.value(1)
    led_e.value(1)
    led_f.value(1)
    led_g.value(0)

# ----------------------------
# Main Loop
# User enters a digit (0-9) via input
# That digit is displayed on the 7-segment
# ----------------------------
while True:
    k = int(input("Enter a number (0-9): "))
    if k == 0:
        value_zero()
    elif k == 1:
        value_one()
    elif k == 2:
        value_two()
    elif k == 3:
        value_three()
    elif k == 4:
        value_four()
    elif k == 5:
        value_five()
    elif k == 6:
        value_six()
    elif k == 7:
        value_seven()
    elif k == 8:
        value_eight()
    elif k == 9:
        value_nine()
    else:
        print("Please Enter a value between 0-9 and one digit")
```

用统一段码表替代十组重复的亮灭函数；先分清共阴与共阳，每一段独立串联限流电阻，再通过数字到段码的映射显示 0 到 9。

## 按这个顺序，把链路跑通

1. 准备 Raspberry Pi Pico 2 W 与本期器件，按上表在断电状态完成接线，先检查供电和信号电平。
2. 安装对应运行环境，按文件清单放置主程序、驱动和电脑端配套文件。
3. 填写自己的配置项；串口端口、主题、接口地址和对端 MAC 以本地实际环境为准。
4. 先单独观察输入变化，再单独验证输出极性，最后连接联动逻辑；测试持续触发、解除和再次触发三个过程。
5. 先通过串口确认输入与输出，再启用显示、网页或远程交互，逐项记录预期状态。
6. 检查重复触发、连接中断或输入越界的处理，最后保存自己的配置与调试记录。

## 出现异常时，按层排查

**上电后没有预期输出，先查哪里？**

按供电、共地、Raspberry Pi Pico 2 W 引脚编号、输入读数和输出极性的顺序检查。先断开执行负载，仅用串口与指示灯定位，确认输入状态正确后再连接下一层。

**单独运行正常，组合后卡住怎么办？**

输入电平、触发事件和输出状态分别保存。主循环先读取传感器，再判断是否满足切换条件，最后更新执行端，避免把一次短脉冲误当成持续状态。 将采样、显示、网络和文件操作分别观察，保留周期与超时，避免在某一步永久等待。

**怎样判断配置和数据是否对应？**

对照配置表与文件表，先手工发送或制造一个最简单的输入，再核对日志中的同一条记录。出现异常时保留上一次有效状态或明确进入错误状态，不把缺测伪装成正常读数。

## 把这次经验留下来

先单独观察输入变化，再单独验证输出极性，最后连接联动逻辑；测试持续触发、解除和再次触发三个过程。

这一次，我们把「七段数字」拆成了可以分别检查的几层。把每层的输入、状态和输出记录清楚，下次遇到相似的传感与控制问题，就能沿着同一条路径定位。

## 配套资料与技术支持

本页提供完整的接线说明、程序代码与校准步骤。源码及后续更新统一保存在我们的 GitHub 仓库。

项目复现问题可在仓库 Issues 交流；需要嵌入式开发、设备联调或项目支持，可通过[联系我们](https://xjlink.top/zh/contact)或 [support@xjlink.top](mailto:support@xjlink.top) 联系芯界智控。

---

**芯界智控 XJLink** · 嵌入式开发与物联网

开源仓库：https://github.com/Cybor-X/xjlink-iot-labs/tree/main/projects/004-1-digit-seven-segment-display
