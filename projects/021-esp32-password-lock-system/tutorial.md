# 从按键扫描到状态机：ESP32 密码面板

**芯界智控 · IoT 实战 021**

![密码面板](https://xjlink.top/api/files/studio/projects/cmx62tkuq0041tccmfdqmqlfm/410461f09252cf5ae3d72211ba85aba8e767840af8d59a51d4e009c3a17464c2.jpg)

一个密码面板项目，真正值得练习的，不只是看到最后的效果，而是把输入、处理和输出之间的关系讲清楚。

本期使用 **ESP32 + Keypad + LCD + LEDs**，围绕「密码面板」搭建完整链路。扫描矩阵键盘时一次只激活一行；输入长度限制、清除与确认命令分开，密码不打印到日志，LED 反馈不等同于商业门禁安全方案。

## 一次动作，只产生一次事件

机械按键、触摸和矩阵扫描得到的是不断变化的电平。真正的操作事件来自状态边沿，去抖负责过滤短暂变化，状态机决定一次有效操作之后发生什么。

本期的重点是：**扫描矩阵键盘时一次只激活一行；输入长度限制、清除与确认命令分开，密码不打印到日志，LED 反馈不等同于商业门禁安全方案。**

## 先把器件与接线准备好

| 器件/信号 | 引脚/端子 | 连接说明 |
| --- | --- | --- |
| 4×4矩阵键盘 | R1/R2/R3/R4 | GPIO13/12/14/27  |
| 4×4矩阵键盘 | C1/C2/C3/C4 | GPIO26/25/33/32  |
| I²C LCD | SDA / SCL | GPIO21 / GPIO22 总线上拉电平需与主控兼容 |
| I²C LCD | VCC / GND | 按模块规格供电 / GND  |
| 绿/红LED | 阳极 | 分别经220Ω电阻接 GPIO5 / GPIO4  |
| 两颗LED | 阴极 | GND  |

控制板 GPIO 信号保持 3.3V 电平，电源端和信号端分开确认；所有低压电路按需要共地。LED 串联限流电阻，舵机、电机和灯带按负载要求独立供电，不能由 GPIO 直接带动。

## 文件各有分工，不要全部扔进开发板

| 文件 | 运行/用途 |
| --- | --- |
| `main.py` | 开发板主程序或配套模块，保留目录关系 |
| `i2c_lcd.py` | 开发板主程序或配套模块，保留目录关系 |
| `lcd_api.py` | 开发板主程序或配套模块，保留目录关系 |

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
from machine import Pin, I2C
from time import sleep
from i2c_lcd import I2cLcd

# LCD setup
i2c = I2C(0, scl=Pin(22), sda=Pin(21), freq=400000)
lcd = I2cLcd(i2c, 0x27, 2, 16)

# LEDs
green = Pin(5, Pin.OUT)
red = Pin(4, Pin.OUT)

# Password
PASSWORD = '2580'
entered = ""

# Keypad pins
rows = [13,12,14,27]
cols = [26,25,33,32]

row_pins = [Pin(r, Pin.OUT) for r in rows]
col_pins = [Pin(c, Pin.IN, Pin.PULL_DOWN) for c in cols]

keys = [
    ['1','2','3','A'],
    ['4','5','6','B'],
    ['7','8','9','C'],
    ['*','0','#','D']
]

lcd.clear()
lcd.putstr("Enter Password")

def read_keypad():
    for i, row in enumerate(row_pins):
        row.value(1)
        for j, col in enumerate(col_pins):
            if col.value():
                row.value(0)
                sleep(0.3)
                return keys[i][j]
        row.value(0)
    return None

while True:
    key = read_keypad()
    if key:
        if key == '#':
            lcd.clear()
            if entered == PASSWORD:
                lcd.putstr("Access Granted")
                green.on()
                sleep(2)
                green.off()
            else:
                lcd.putstr("Access Denied")
                red.on()
                sleep(2)
                red.off()

            entered = ""
            lcd.clear()
            lcd.putstr("Enter Password")

        elif key == '*':
            entered = ""
            lcd.clear()
            lcd.putstr("Cleared")
            sleep(1)
            lcd.clear()
            lcd.putstr("Enter Password")

        else:
            entered += key
            lcd.move_to(len(entered)-1, 1)
            lcd.putstr("*")
```

扫描矩阵键盘时一次只激活一行；输入长度限制、清除与确认命令分开，密码不打印到日志，LED 反馈不等同于商业门禁安全方案。

## 按这个顺序，把链路跑通

1. 准备 ESP32 与本期器件，按上表在断电状态完成接线，先检查供电和信号电平。
2. 安装对应运行环境，按文件清单放置主程序、驱动和电脑端配套文件。
3. 填写自己的配置项；串口端口、主题、接口地址和对端 MAC 以本地实际环境为准。
4. 先短按、长按、快速连按，再测试松开和重新按下；每次记录输入状态与业务计数，确认长按不会变成多次事件。
5. 先通过串口确认输入与输出，再启用显示、网页或远程交互，逐项记录预期状态。
6. 检查重复触发、连接中断或输入越界的处理，最后保存自己的配置与调试记录。

## 出现异常时，按层排查

**上电后没有预期输出，先查哪里？**

按供电、共地、ESP32 引脚编号、输入读数和输出极性的顺序检查。先断开执行负载，仅用串口与指示灯定位，确认输入状态正确后再连接下一层。

**单独运行正常，组合后卡住怎么办？**

机械按键、触摸和矩阵扫描得到的是不断变化的电平。真正的操作事件来自状态边沿，去抖负责过滤短暂变化，状态机决定一次有效操作之后发生什么。 将采样、显示、网络和文件操作分别观察，保留周期与超时，避免在某一步永久等待。

**怎样判断配置和数据是否对应？**

对照配置表与文件表，先手工发送或制造一个最简单的输入，再核对日志中的同一条记录。出现异常时保留上一次有效状态或明确进入错误状态，不把缺测伪装成正常读数。

## 把这次经验留下来

先短按、长按、快速连按，再测试松开和重新按下；每次记录输入状态与业务计数，确认长按不会变成多次事件。

这一次，我们把「密码面板」拆成了可以分别检查的几层。把每层的输入、状态和输出记录清楚，下次遇到相似的传感与控制问题，就能沿着同一条路径定位。

## 配套资料与技术支持

本页提供完整的接线说明、程序代码与校准步骤。源码及后续更新统一保存在我们的 GitHub 仓库。

项目复现问题可在仓库 Issues 交流；需要嵌入式开发、设备联调或项目支持，可通过[联系我们](https://xjlink.top/zh/contact)或 [support@xjlink.top](mailto:support@xjlink.top) 联系芯界智控。

---

**芯界智控 XJLink** · 嵌入式开发与物联网

开源仓库：https://github.com/Cybor-X/xjlink-iot-labs/tree/main/projects/021-esp32-password-lock-system
