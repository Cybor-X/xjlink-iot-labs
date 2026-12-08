# 把三种颜色调在一起：ESP32 RGB 调色灯

**芯界智控 · IoT 实战 006**

![三色调光](https://xjlink.top/api/files/studio/projects/cmx62tq79004rtccmk3txuqbp/9061c3a99fb04b91818d9187b21f058c9b711f89e4025bf9f04c34b4ad2fa1f7.jpg)

一个三色调光项目，真正值得练习的，不只是看到最后的效果，而是把输入、处理和输出之间的关系讲清楚。

本期使用 **ESP32 + 3 Potentiometers + RGB LED**，围绕「三色调光」搭建完整链路。三个电位器分别输入 ADC，三个 PWM 通道分别驱动 RGB；共阳和共阴的占空比方向不同，每个颜色通道都应有限流电阻。

## 从变化的电压开始

传感器给出的首先是电压和原始读数。先建立输入范围，再做平均或状态判断，最后才进入灯光、显示与上报。这样可以把接线、采样和业务阈值分开定位。

本期的重点是：**三个电位器分别输入 ADC，三个 PWM 通道分别驱动 RGB；共阳和共阴的占空比方向不同，每个颜色通道都应有限流电阻。**

## 先把器件与接线准备好

| 器件/信号 | 引脚/端子 | 连接说明 |
| --- | --- | --- |
| RGB LED（共阴） | R/G/B 阳极 | 分别经220Ω电阻接 GPIO25/GPIO26/GPIO27  |
| RGB LED | 公共阴极 | GND 使用共阳型时需调整程序 invert，不能混用接线 |
| 红/绿/蓝电位器 | 滑动端 | 分别接 GPIO36/GPIO39/GPIO34  |
| 三个电位器 | 两端 | 3.3V 与 GND  |

控制板 GPIO 信号保持 3.3V 电平，电源端和信号端分开确认；所有低压电路按需要共地。LED 串联限流电阻，舵机、电机和灯带按负载要求独立供电，不能由 GPIO 直接带动。

## 文件各有分工，不要全部扔进开发板

| 文件 | 运行/用途 |
| --- | --- |
| `main.py` | 开发板主程序或配套模块，保留目录关系 |

适配 ESP32 的 MicroPython 固件与 Thonny，桌面程序使用独立 Python 环境。

逐文件核对下表中的运行位置，保持驱动与主程序相对目录不变。

## 先配置，再运行

| 配置项 | 填写内容 |
| --- | --- |
| 引脚与参数 | 对照接线表核对；阈值与范围用本地输入确定 |

参数表里的占位符需要替换为自己的配置；不要将设备凭据、客户信息或真实人员数据写入公开仓库。

## 主程序实现：先看数据怎样流动

下面是 `main.py`，与上面的接线、配置和文件清单配合使用。

```python
# ESP32 MicroPython - RGB controlled by 3 potentiometers (common-cathode example)
from machine import ADC, Pin, PWM
import time

# PWM pins for RGB
p_r = PWM(Pin(25), freq=1000)  # R
p_g = PWM(Pin(26), freq=1000)  # G
p_b = PWM(Pin(27), freq=1000)  # B

# ADC pins for pots
a_r = ADC(Pin(36))  # Pot for R
a_r.atten(ADC.ATTN_11DB)
a_g = ADC(Pin(39))
a_g.atten(ADC.ATTN_11DB)
a_b = ADC(Pin(34))
a_b.atten(ADC.ATTN_11DB)

# Helper: map ADC (0-4095) to PWM duty (0-1023)
def map_adc_to_duty(x):
    return int((x / 4095) * 1023) 
# If you have common-anode LED, set invert = True
invert = False

while True:
    # Read potentiometer values
    raw_r = a_r.read()
    raw_g = a_g.read()
    raw_b = a_b.read()

    # Map to PWM duty
    r = map_adc_to_duty(raw_r)
    g = map_adc_to_duty(raw_g)
    b = map_adc_to_duty(raw_b)

    if invert:
        r = 1023 - r
        g = 1023 - g
        b = 1023 - b

    # Apply PWM
    p_r.duty(r)
    p_g.duty(g)
    p_b.duty(b)

    # Print live values
    print("ADC R: {:4d}  G: {:4d}  B: {:4d}  |  PWM R: {:4d}  G: {:4d}  B: {:4d}".format(
        raw_r, raw_g, raw_b, r, g, b
    ))

    time.sleep_ms(200)
```

三个电位器分别输入 ADC，三个 PWM 通道分别驱动 RGB；共阳和共阴的占空比方向不同，每个颜色通道都应有限流电阻。

## 按这个顺序，把链路跑通

1. 准备 ESP32 与本期器件，按上表在断电状态完成接线，先检查供电和信号电平。
2. 安装对应运行环境，按文件清单放置主程序、驱动和电脑端配套文件。
3. 填写自己的配置项；串口端口、主题、接口地址和对端 MAC 以本地实际环境为准。
4. 分别观察输入的两个端点和稳定区间，记录最小值、最大值以及波动幅度；阈值与换算参数以本机记录为依据。
5. 先通过串口确认输入与输出，再启用显示、网页或远程交互，逐项记录预期状态。
6. 检查重复触发、连接中断或输入越界的处理，最后保存自己的配置与调试记录。

## 出现异常时，按层排查

**上电后没有预期输出，先查哪里？**

按供电、共地、ESP32 引脚编号、输入读数和输出极性的顺序检查。先断开执行负载，仅用串口与指示灯定位，确认输入状态正确后再连接下一层。

**单独运行正常，组合后卡住怎么办？**

传感器给出的首先是电压和原始读数。先建立输入范围，再做平均或状态判断，最后才进入灯光、显示与上报。这样可以把接线、采样和业务阈值分开定位。 将采样、显示、网络和文件操作分别观察，保留周期与超时，避免在某一步永久等待。

**怎样判断配置和数据是否对应？**

对照配置表与文件表，先手工发送或制造一个最简单的输入，再核对日志中的同一条记录。出现异常时保留上一次有效状态或明确进入错误状态，不把缺测伪装成正常读数。

## 把这次经验留下来

分别观察输入的两个端点和稳定区间，记录最小值、最大值以及波动幅度；阈值与换算参数以本机记录为依据。

这一次，我们把「三色调光」拆成了可以分别检查的几层。把每层的输入、状态和输出记录清楚，下次遇到相似的传感与控制问题，就能沿着同一条路径定位。

## 配套资料与技术支持

本页提供完整的接线说明、程序代码与校准步骤。源码及后续更新统一保存在我们的 GitHub 仓库。

项目复现问题可在仓库 Issues 交流；需要嵌入式开发、设备联调或项目支持，可通过[联系我们](https://xjlink.top/zh/contact)或 [support@xjlink.top](mailto:support@xjlink.top) 联系芯界智控。

---

**芯界智控 XJLink** · 嵌入式开发与物联网

开源仓库：https://github.com/Cybor-X/xjlink-iot-labs/tree/main/projects/006-rgb-color-mixer-using-potentiometers
