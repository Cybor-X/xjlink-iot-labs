# 01 · 从能亮到不乱闪：ESP32 光控夜灯

用经典 ESP32、光敏电阻与普通 LED 学习 ADC 采样、平滑处理、双阈值迟滞和校准。

- [完整教程](tutorial.md)
- [主程序](code/main.py)
- [独立校准程序](code/calibrate.py)
- [接线图](wiring.svg)
- [官网资料页](https://xjlink.top/zh/notes/iot-cmx62srnj000btccmz0gpsfyt)

## 接线

```text
3.3V ── LDR ──●── 10kΩ ── GND
              │
            GPIO34

GPIO23 ── 220Ω ── LED 阳极 → LED 阴极 ── GND
```

GPIO34 用作输入，GPIO23 用作外接 LED 输出。禁止将 5V 接入采样节点；不同 ESP32 系列不能直接照搬本例引脚。

## 运行

1. 安装适配经典 ESP32 开发板的 MicroPython 固件。
2. 断电接线，检查 LED 极性、电阻和共地。
3. 用 Thonny 单独运行 `calibrate.py`，记录明亮与遮光读数区间。
4. 在 `main.py` 中修改 `DARK_ON` 与 `BRIGHT_OFF`，确保前者小于后者。
5. 停止校准脚本后运行主程序，观察原始值、平滑值与 LED 状态。

1200 与 1800 是初始配置示例，不是通用阈值。ADC 原始读数不能直接标作照度 lux。

## 相对参考项目的改进

- LED 输出改用 GPIO23；
- 新增指数平滑，减弱部分瞬时波动；
- 用两个阈值分别控制开关，在中间带保持原状态；
- 提供独立校准脚本、状态日志和退出关灯逻辑；
- 重新组织中文讲解与排查步骤。

参考项目及固定版本见 [SOURCE.md](SOURCE.md)。

## 验证范围

已检查 Python 语法，并以模拟 ADC/LED 输入执行主程序，核对明亮→遮光→中间带→明亮的状态变化。

**尚未完成 MicroPython 固件编译、板上运行或实物验证。** 接线图表示连接关系，不是面包板孔位图。

## 反馈与支持

文档纠错和复现问题请使用 Issues。涉及项目资料与研发合作，请联系 [芯界智控技术支持](https://xjlink.top/zh/contact)，邮箱 support@xjlink.top。
