# 芯界智控 · IoT 实战资料库

围绕真实的小项目，整理可阅读、可下载、可追溯的嵌入式与物联网学习资料。

公众号用于讲解，官网用于阅读教程与联系技术支持，本仓库统一保存源码、接线说明和版本记录。

## 项目目录

<!-- studio:projects:start -->
| 编号 | 项目 | 平台 | 资料 |
| --- | --- | --- | --- |
| 01 | [更稳的光控夜灯](projects/001-esp32-night-light/) | 经典 ESP32 + MicroPython | 平滑采样、双阈值迟滞、独立校准 |
| 02 | [旋钮一转，亮度随心：ESP32 无级调光实战](projects/002-dimmer-led-using-potentiometer/) | ESP32 | [教程](projects/002-dimmer-led-using-potentiometer/tutorial.md) · [源码](projects/002-dimmer-led-using-potentiometer/code/) · [官网](https://xjlink.top/zh/notes/iot-cmx62su7y0011tccmt57j9fjm) |
| 03 | [把温湿度放进浏览器：ESP32 小型环境看板](projects/003-dht11-temperature-humidity-web-server/) | ESP32 | [教程](projects/003-dht11-temperature-humidity-web-server/tutorial.md) · [源码](projects/003-dht11-temperature-humidity-web-server/code/) · [官网](https://xjlink.top/zh/notes/iot-cmx62su0z000ztccmy9lszyl8) |
| 04 | [七段灯怎样拼出数字：Pico 数码管入门](projects/004-1-digit-seven-segment-display/) | Raspberry Pi Pico 2 W | [教程](projects/004-1-digit-seven-segment-display/tutorial.md) · [源码](projects/004-1-digit-seven-segment-display/code/) · [官网](https://xjlink.top/zh/notes/iot-cmx62ts1g0051tccmzxrdwdw2) |
| 05 | [不再整屏闪烁：做一台 LCD 温湿度小站](projects/005-mini-weather-station-dht11-lcd/) | ESP8266 | [教程](projects/005-mini-weather-station-dht11-lcd/tutorial.md) · [源码](projects/005-mini-weather-station-dht11-lcd/code/) · [官网](https://xjlink.top/zh/notes/iot-cmx62stuj000xtccmafl3h53k) |
| 06 | [把三种颜色调在一起：ESP32 RGB 调色灯](projects/006-rgb-color-mixer-using-potentiometers/) | ESP32 | [教程](projects/006-rgb-color-mixer-using-potentiometers/tutorial.md) · [源码](projects/006-rgb-color-mixer-using-potentiometers/code/) · [官网](https://xjlink.top/zh/notes/iot-cmx62tq79004rtccmk3txuqbp) |
| 07 | [让数值变成一条光带：十灯电位器可视化](projects/007-potentiometer-bar-graph-display/) | ESP32 | [教程](projects/007-potentiometer-bar-graph-display/tutorial.md) · [源码](projects/007-potentiometer-bar-graph-display/code/) · [官网](https://xjlink.top/zh/notes/iot-cmx62to5d004htccmjpyyyfny) |
| 08 | [看懂 MQ-4 的变化：气体传感与蜂鸣提示](projects/008-mq4-gas-leak-detection-system/) | ESP32 | [教程](projects/008-mq4-gas-leak-detection-system/tutorial.md) · [源码](projects/008-mq4-gas-leak-detection-system/code/) · [官网](https://xjlink.top/zh/notes/iot-cmx62tc5o002ztccmhj9gfnvg) |
| 09 | [断网也能走时：DS3231 实时时钟入门](projects/009-basic-rtc-clock-serial-monitor-display/) | ESP8266 | [教程](projects/009-basic-rtc-clock-serial-monitor-display/tutorial.md) · [源码](projects/009-basic-rtc-clock-serial-monitor-display/code/) · [官网](https://xjlink.top/zh/notes/iot-cmx62sru9000dtccmo3d7zs4c) |
| 10 | [按一下只计一次：ESP8266 网页计数器](projects/010-iot-button-counter-using-esp8266-micropython/) | ESP8266 | [教程](projects/010-iot-button-counter-using-esp8266-micropython/tutorial.md) · [源码](projects/010-iot-button-counter-using-esp8266-micropython/code/) · [官网](https://xjlink.top/zh/notes/iot-cmx62t6vf002jtccm5hkzgz6c) |
| 11 | [用八乘八像素讲故事：MAX7219 点阵动画](projects/011-micropython-based-8-8-led-matrix-animation-display-using-esp8266/) | ESP8266 | [教程](projects/011-micropython-based-8-8-led-matrix-animation-display-using-esp8266/tutorial.md) · [源码](projects/011-micropython-based-8-8-led-matrix-animation-display-using-esp8266/code/) · [官网](https://xjlink.top/zh/notes/iot-cmx62tfx3003ctccmjbw94ddw) |
| 12 | [有人经过再亮灯：Pico PIR 活动提示器](projects/012-pir-motion-detector-using-raspberry-pi-pico-2w-micropython/) | Raspberry Pi Pico 2 W | [教程](projects/012-pir-motion-detector-using-raspberry-pi-pico-2w-micropython/tutorial.md) · [源码](projects/012-pir-motion-detector-using-raspberry-pi-pico-2w-micropython/code/) · [官网](https://xjlink.top/zh/notes/iot-cmx62tjl2003utccmbhxep88z) |
| 13 | [不用 Wi-Fi 也能控灯：HC-05 串口蓝牙入门](projects/013-bluetooth-based-wireless-led-control-system/) | Raspberry Pi Pico 2 W | [教程](projects/013-bluetooth-based-wireless-led-control-system/tutorial.md) · [源码](projects/013-bluetooth-based-wireless-led-control-system/code/) · [官网](https://xjlink.top/zh/notes/iot-cmx62ssel000jtccmt4isibjr) |
| 14 | [把舵机旋钮搬进网页：Pico W 角度控制](projects/014-pico-w-web-servo-controller/) | Raspberry Pi Pico 2 W | [教程](projects/014-pico-w-web-servo-controller/tutorial.md) · [源码](projects/014-pico-w-web-servo-controller/code/) · [官网](https://xjlink.top/zh/notes/iot-cmx62tno1004ftccm3cvbhsw7) |
| 15 | [给桌面一个小窗口：OLED 温湿度显示](projects/015-climapixel-mini-weather-display/) | ESP8266 | [教程](projects/015-climapixel-mini-weather-display/tutorial.md) · [源码](projects/015-climapixel-mini-weather-display/code/) · [官网](https://xjlink.top/zh/notes/iot-cmx62stbc000rtccmlw7jplnp) |
| 16 | [四位数码管也能记账：TM1637 按键计数](projects/016-tm1637-button-press-counter-using-esp8266-micropython/) | ESP8266 | [教程](projects/016-tm1637-button-press-counter-using-esp8266-micropython/tutorial.md) · [源码](projects/016-tm1637-button-press-counter-using-esp8266-micropython/code/) · [官网](https://xjlink.top/zh/notes/iot-cmx62sx62001ptccmy4xkqqjw) |
| 17 | [浏览器里的一个开关：Pico W 继电器控制](projects/017-iot-relay-control-web-server-raspberry-pi-pico-2w/) | Raspberry Pi Pico 2 W | [教程](projects/017-iot-relay-control-web-server-raspberry-pi-pico-2w/tutorial.md) · [源码](projects/017-iot-relay-control-web-server-raspberry-pi-pico-2w/code/) · [官网](https://xjlink.top/zh/notes/iot-cmx62t8vs002ntccm8juylca5) |
| 18 | [手机开关到硬件输出：Blynk 继电器实战](projects/018-blynk-based-iot-relay-control-raspberry-pi-pico-2-w/) | Raspberry Pi Pico 2 W | [教程](projects/018-blynk-based-iot-relay-control-raspberry-pi-pico-2-w/tutorial.md) · [源码](projects/018-blynk-based-iot-relay-control-raspberry-pi-pico-2-w/code/) · [官网](https://xjlink.top/zh/notes/iot-cmx62ssla000ltccmoq9f65d5) |
| 19 | [让时钟自己对时：ESP8266 数码时钟](projects/019-ntp-digital-clock-using-tm1637-esp8266-micropython/) | ESP8266 | [教程](projects/019-ntp-digital-clock-using-tm1637-esp8266-micropython/tutorial.md) · [源码](projects/019-ntp-digital-clock-using-tm1637-esp8266-micropython/code/) · [官网](https://xjlink.top/zh/notes/iot-cmx62swzp001ntccmlgcdcnsw) |
| 20 | [物体靠近就提示：红外检测与声光联动](projects/020-smart-ir-object-detection-system/) | ESP8266 | [教程](projects/020-smart-ir-object-detection-system/tutorial.md) · [源码](projects/020-smart-ir-object-detection-system/code/) · [官网](https://xjlink.top/zh/notes/iot-cmx62tu2s0057tccmfaci8kb9) |
| 21 | [从按键扫描到状态机：ESP32 密码面板](projects/021-esp32-password-lock-system/) | ESP32 | [教程](projects/021-esp32-password-lock-system/tutorial.md) · [源码](projects/021-esp32-password-lock-system/code/) · [官网](https://xjlink.top/zh/notes/iot-cmx62tkuq0041tccmfdqmqlfm) |
| 22 | [手机一点，风扇启动：Pico W 低压风扇控制](projects/022-blynk-controlled-dc-brushless-fan/) | Raspberry Pi Pico 2 W | [教程](projects/022-blynk-controlled-dc-brushless-fan/tutorial.md) · [源码](projects/022-blynk-controlled-dc-brushless-fan/code/) · [官网](https://xjlink.top/zh/notes/iot-cmx62ssre000ntccm00nnugwq) |
| 23 | [让开发板成为热点：ESP32 本地接入点](projects/023-esp32-hotspot-setup/) | ESP32 | [教程](projects/023-esp32-hotspot-setup/tutorial.md) · [源码](projects/023-esp32-hotspot-setup/code/) · [官网](https://xjlink.top/zh/notes/iot-cmx62svc40019tccmmmc1ogfg) |

已同步 23 个项目，点击项目名称或资料链接查看。
<!-- studio:projects:end -->

## 从这里开始

1. 进入项目目录，阅读器件与开发板要求。
2. 对照接线说明，在断电状态下接线。
3. 先运行校准程序，再运行主程序。
4. 反馈问题时附上开发板型号、固件版本和日志。

实验程序不等于可直接交付的工业产品。各项目说明会标注实际验证范围，未完成实物验证的项目不作已验证承诺。

## 技术支持

- 使用问题、复现记录、文档纠错：通过本仓库 Issues 反馈。
- 项目资料咨询、接口联调及研发合作：[芯界智控技术支持](https://xjlink.top/zh/contact)。
- 技术支持邮箱：support@xjlink.top。

不要在公开 Issues 中提交 API Key、客户资料、设备凭据或其他敏感信息。详见 [SUPPORT.md](SUPPORT.md)。

## 来源与声明

项目会说明参考来源及本仓库的改进内容。代码采用 MIT 许可，原项目的版权及许可声明保留在 [third_party](third_party/) 中；图片的使用范围见项目说明。

**芯界智控 XJLink** · 嵌入式开发 · 物联网 · 软硬件系统研发
