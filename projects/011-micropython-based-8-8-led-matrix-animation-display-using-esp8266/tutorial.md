# 用八乘八像素讲故事：MAX7219 点阵动画

**芯界智控 · IoT 实战 011**

![像素心跳](https://xjlink.top/api/files/studio/projects/cmx62tfx3003ctccmjbw94ddw/e3c669ebf7037d5a23b6600abb4eaebf8b1236c9bfc6fb79b0930cd2b5aea4f0.jpg)

一个像素心跳项目，真正值得练习的，不只是看到最后的效果，而是把输入、处理和输出之间的关系讲清楚。

本期使用 **ESP8266 + MAX7219 8×8 LED Matrix**，围绕「像素心跳」搭建完整链路。把图案整理为固定帧数组，用帧间隔控制节奏；先验证矩阵方向和单点点亮，再切换动画，避免把驱动扫描和业务帧刷新混为一谈。

## 先整理数据，再刷新屏幕

屏幕是状态的呈现层，不负责决定传感器何时采样。数据更新与绘图节拍分开，先在缓冲区完成一帧，再统一刷新，既减少闪烁也便于排查数据是否变化。

本期的重点是：**把图案整理为固定帧数组，用帧间隔控制节奏；先验证矩阵方向和单点点亮，再切换动画，避免把驱动扫描和业务帧刷新混为一谈。**

## 先把器件与接线准备好

| 器件/信号 | 引脚/端子 | 连接说明 |
| --- | --- | --- |
| 对应模块 / 器件 | VCC | 3V3  |
| 对应模块 / 器件 | GND | GND  |
| 对应模块 / 器件 | DIN | D7 (GPIO13)  |
| 对应模块 / 器件 | CS | D8 (GPIO15)  |
| 对应模块 / 器件 | CLK | D5 (GPIO14)  |

控制板 GPIO 信号保持 3.3V 电平，电源端和信号端分开确认；所有低压电路按需要共地。LED 串联限流电阻，舵机、电机和灯带按负载要求独立供电，不能由 GPIO 直接带动。 ESP8266 芯片 ADC 与具体开发板 A0 的可用量程不同，模拟输入前先核对板载分压。

## 文件各有分工，不要全部扔进开发板

| 文件 | 运行/用途 |
| --- | --- |
| `main.py` | 开发板主程序或配套模块，保留目录关系 |
| `DIYables_MicroPython_LED_Matrix.py` | 开发板主程序或配套模块，保留目录关系 |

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
from machine import Pin, SPI
from time import sleep
from DIYables_MicroPython_LED_Matrix import Max7219

# Initialize SPI interface
# ESP8266 SPI1 uses:
# SCK  -> GPIO14 (D5)
# MOSI -> GPIO13 (D7)
spi = SPI(1, baudrate=10000000)

# Chip Select pin for MAX7219 (CS -> GPIO15 / D8)
cs = Pin(15, Pin.OUT)

# Create display object for 1 MAX7219 matrix
display = Max7219(spi, cs, num_matrices=1)

# Set display brightness (0–15)
display.set_brightness(15)

# Clear any previous garbage on matrix
display.clear()
display.show()

# First heart pattern (Frame 1)
heart = [
  0b00000000,
  0b01100110,
  0b11111111,
  0b11111111,
  0b11111111,
  0b01111110,
  0b00111100,
  0b00011000
]

# Second heart pattern (Frame 2)
heart_2 = [
  0b01100110,
  0b10011101,
  0b10000001,
  0b10000001,
  0b01000010,
  0b00100100,
  0b00011000,
  0b00000000
]

# Infinite animation loop
while True:
    # ----------------------------
    # Display Heart Frame 1
    # ----------------------------
    display.clear()                      # Clear screen buffer
    display.show()                       # Update display
    display.print_custom_char(heart, col=0)  # Print heart at column 0
    display.show()                       # Show frame on LED matrix
    sleep(1)                             # Hold for 1 second

    # ----------------------------
    # Display Heart Frame 2
    # ----------------------------
    display.clear()
    display.show()
    display.print_custom_char(heart_2, col=0)
    display.show()
    sleep(1)
```

把图案整理为固定帧数组，用帧间隔控制节奏；先验证矩阵方向和单点点亮，再切换动画，避免把驱动扫描和业务帧刷新混为一谈。

## 按这个顺序，把链路跑通

1. 准备 ESP8266 与本期器件，按上表在断电状态完成接线，先检查供电和信号电平。
2. 安装对应运行环境，按文件清单放置主程序、驱动和电脑端配套文件。
3. 填写自己的配置项；串口端口、主题、接口地址和对端 MAC 以本地实际环境为准。
4. 先显示固定字符或单个像素，确认地址、方向和分辨率，再接入实时数据；最后检查长文本、旧字符残留与网络中断时的画面。
5. 先通过串口确认输入与输出，再启用显示、网页或远程交互，逐项记录预期状态。
6. 检查重复触发、连接中断或输入越界的处理，最后保存自己的配置与调试记录。

## 出现异常时，按层排查

**上电后没有预期输出，先查哪里？**

按供电、共地、ESP8266 引脚编号、输入读数和输出极性的顺序检查。先断开执行负载，仅用串口与指示灯定位，确认输入状态正确后再连接下一层。

**单独运行正常，组合后卡住怎么办？**

屏幕是状态的呈现层，不负责决定传感器何时采样。数据更新与绘图节拍分开，先在缓冲区完成一帧，再统一刷新，既减少闪烁也便于排查数据是否变化。 将采样、显示、网络和文件操作分别观察，保留周期与超时，避免在某一步永久等待。

**怎样判断配置和数据是否对应？**

对照配置表与文件表，先手工发送或制造一个最简单的输入，再核对日志中的同一条记录。出现异常时保留上一次有效状态或明确进入错误状态，不把缺测伪装成正常读数。

## 把这次经验留下来

先显示固定字符或单个像素，确认地址、方向和分辨率，再接入实时数据；最后检查长文本、旧字符残留与网络中断时的画面。

这一次，我们把「像素心跳」拆成了可以分别检查的几层。把每层的输入、状态和输出记录清楚，下次遇到相似的传感与控制问题，就能沿着同一条路径定位。

## 配套资料与技术支持

本页提供完整的接线说明、程序代码与校准步骤。源码及后续更新统一保存在我们的 GitHub 仓库。

项目复现问题可在仓库 Issues 交流；需要嵌入式开发、设备联调或项目支持，可通过[联系我们](https://xjlink.top/zh/contact)或 [support@xjlink.top](mailto:support@xjlink.top) 联系芯界智控。

---

**芯界智控 XJLink** · 嵌入式开发与物联网

开源仓库：https://github.com/Cybor-X/xjlink-iot-labs/tree/main/projects/011-micropython-based-8-8-led-matrix-animation-display-using-esp8266
