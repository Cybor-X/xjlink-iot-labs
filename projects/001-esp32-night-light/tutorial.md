# 天黑自动亮灯，为什么总在临界点闪？用 ESP32 做一盏更稳的光控夜灯

**芯界智控 · 小项目，讲清一个工程问题**

遮住光敏电阻，灯亮；拿开手，灯灭。

一盏光控夜灯，看起来只需要一句判断：光线暗，就开灯。

可一旦把它放到窗边、走廊或者台灯旁边，你可能会遇到另一种现象：环境明明没怎么变，LED 却在亮和灭之间来回切换。

问题往往不在“能不能读到光”，而在于：**程序有没有给变化留一点余地。**

这期我们用 ESP32 和光敏电阻做一个低压 LED 夜灯，并在基础方案上加入平滑采样、双阈值和独立校准。目标很具体：从“能亮”再往前走一步，让它在临界光照下更从容。

> 本文是代码与资料核对后的教程稿，尚未完成实物验证。请按自己的开发板核对引脚，断电接线，并先做校准。本例只控制低压 LED。

## 先把电路搭对：暗的时候，读数应该变小

本例使用**经典 ESP32 开发板**。ESP32-S3、C3 等型号的 ADC 引脚不同，请不要直接照搬编号。

准备这些器件就够了：ESP32 开发板一块、光敏电阻一只、10kΩ 电阻一只、普通 LED 一只、220Ω 限流电阻一只，以及面包板和连接线。

光敏电阻不直接输出“亮度数值”。我们先用它和 10kΩ 电阻组成分压电路：

```text
3.3V ── 光敏电阻 ──●── 10kΩ ── GND
                  │
                GPIO34

GPIO23 ── 220Ω ── LED 阳极 → LED 阴极 ── GND
```

接线的方向很重要。按这张图，光照增强时，光敏电阻阻值通常下降，采样节点电压升高；遮住光敏电阻时，读数通常下降。

因此，本例遵循的判断方向是：**数值较小，认为偏暗；数值较大，认为偏亮。**

这里把 LED 输出改到 GPIO23，方便将采样与输出分开，也避开基础方案所用 GPIO2 的启动配置问题。GPIO34 只负责采样，不拿来驱动 LED。220Ω 电阻与 LED 串联，不能省略。

所有接线都使用 3.3V 电源与共地。不要把 5V 接进采样节点，也不要把这张低压实验图直接用于市电灯具。

## 闪烁的原因：同一个门槛，既管开，也管关

最简单的程序只有一个阈值：低于它开灯，高于它关灯。

当读数刚好在阈值附近轻微波动时，程序就可能不断改变主意。光照变化、电源扰动、面包板接触情况，都可能让读数产生波动。

如果把“开”和“关”放在同一条线上，微小波动就会被放大成一次开关动作。

我们给它加一个缓冲区：

- 暗到 `DARK_ON` 以下，才允许开灯。
- 亮到 `BRIGHT_OFF` 以上，才允许关灯。
- 两个阈值之间，保持上一次状态。

这就是**迟滞控制**。它不是简单地把判断变慢，而是让开启和关闭使用不同条件。

再配合平滑采样：每次保留上一轮结果的 75%，加入本次新读数的 25%。这样能减弱部分瞬时波动的影响，但也会带来一定响应延迟。这是本例主动做出的取舍。

## 别先猜阈值，先跑一次校准

配套资料里提供了独立的 `calibrate.py`。先运行它，分别观察明亮、遮光两种状态下的读数范围，再启动主程序。

假设你记录到的偏暗读数是 `D`、偏亮读数是 `B`，并且 `D < B`，可以先在两者之间分出两条线：

```text
开灯阈值 = D + (B - D) / 3
关灯阈值 = D + 2 × (B - D) / 3
```

这是一个调试起点，不是每套硬件通用的答案。如果明暗两组读数明显重叠，应先排查电路、供电和实际光照差异，而不是继续微调一个“神奇数字”。

主程序中的 `1200` 和 `1800` 是配置示例，需要替换成你自己的校准值。ADC 原始读数也不能直接标成照度 lux。

## 程序怎样记住“上一次的决定”

真正决定灯状态的是下面这段逻辑：

```python
if not is_on and filtered <= DARK_ON:
    is_on = True
elif is_on and filtered >= BRIGHT_OFF:
    is_on = False
```

注意，这里除了读数，还检查了 `is_on`。灯已经亮着时，不会因为读数刚刚超过开灯阈值就立即熄灭，而是等它继续升到关灯阈值。

完整代码还做了三件便于调试的小事：每 100ms 采样一次、每秒打印原始值与平滑值、停止程序时关闭 LED。下面给出完整的 `main.py`，可与资料包中的校准脚本配合使用。

```python
# XJLink light-controlled LED example for classic ESP32.
# ADC34: LDR divider input. GPIO23: external LED via 220 ohm resistor.
# Starting thresholds only; calibrate them for your own light conditions.
from machine import ADC, Pin
from time import sleep_ms, ticks_ms, ticks_diff

LDR_PIN = 34
LED_PIN = 23
DARK_ON = 1200
BRIGHT_OFF = 1800

if not 0 <= DARK_ON < BRIGHT_OFF <= 4095:
    raise ValueError("Require 0 <= DARK_ON < BRIGHT_OFF <= 4095")

sensor = ADC(Pin(LDR_PIN))
sensor.atten(ADC.ATTN_11DB)
sensor.width(ADC.WIDTH_12BIT)
led = Pin(LED_PIN, Pin.OUT, value=0)

filtered = sensor.read()
is_on = False
last_log = ticks_ms()

try:
    while True:
        raw = sensor.read()
        # Exponential smoothing: 75% previous value + 25% new reading.
        filtered = (3 * filtered + raw) // 4

        # Hysteresis: keep the previous state inside the middle band.
        if not is_on and filtered <= DARK_ON:
            is_on = True
        elif is_on and filtered >= BRIGHT_OFF:
            is_on = False

        led.value(1 if is_on else 0)
        now = ticks_ms()
        if ticks_diff(now, last_log) >= 1000:
            print("raw={} filtered={} LED={}".format(
                raw, filtered, "ON" if is_on else "OFF"))
            last_log = now
        sleep_ms(100)
except KeyboardInterrupt:
    pass
finally:
    led.off()

```

## 按这个顺序检查，少走一点弯路

第一次运行，先不要追求“特别灵敏”。

先确认遮光和照亮时读数确实按预期变化；再确认 GPIO23 上的外接 LED 能正常亮灭；最后再调整两个阈值之间的距离。

**灯一直亮或一直灭**，先看串口数值和阈值是否匹配，再看 LED 极性与共地。

**手拿开以后反而亮了**，先核对光敏电阻和固定电阻的位置。分压方向换了，判断方向也会跟着变。

**仍然会闪烁**，先观察波动幅度。适当拉开两条阈值，检查接触和供电；也要注意 LED 自己的光是否照到了传感器，形成反馈。

**响应太慢**，可以调整平滑比例与采样周期，但要同时观察噪声是否重新变明显。稳定和灵敏需要一起权衡。

## 一个小夜灯，练的是完整的调试过程

这次改进没有堆很多器件。相比基础的单阈值方案，我们把重点放在了四件事上：输出引脚的选择、读数的平滑、开关条件的分离，以及可重复的校准步骤。

它们不只适用于光控灯。以后做温度风扇、液位提醒、声音触发等项目，也会再次遇到“读数在门槛附近变化，该怎么处理”的问题。

**把一个小项目做扎实，就是在练下一次能复用的工程习惯。**

完整源码、独立校准脚本、接线说明和版本资料放在配套网页中，点击文末“阅读原文”即可查看。网站作为资料库保存这一版内容，方便下载、反馈和后续修订。

---

**芯界智控**｜嵌入式开发 · 物联网 · 软硬件系统研发

参考致谢：本期选题参考 Kritish Mohapatra 的光敏夜灯项目；本文重新组织讲解与程序实现，新增平滑采样、双阈值控制和校准流程。来源与第三方声明随资料包保留。


完整源码：[本项目 code 目录](code/)

技术支持：https://xjlink.top/zh/contact · support@xjlink.top

参考来源：https://github.com/kritishmohapatra/100_Days_100_IoT_Projects/tree/191540546ad7befe5fc67be264fc28eda3cb3586/Auto_Night_Light_using_LDR_(ESP32_%2B_MicroPython)
