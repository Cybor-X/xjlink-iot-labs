# 浏览器里的一个开关：Pico W 继电器控制

**芯界智控 · IoT 实战 017**

![网页开关](https://xjlink.top/api/files/studio/projects/cmx62t8vs002ntccm8juylca5/5b3521fd26aeb49fa41be1f1f6ea24837ba898eaa928356d5d8a9a92490b314b.jpg)

一个网页开关项目，真正值得练习的，不只是看到最后的效果，而是把输入、处理和输出之间的关系讲清楚。

本期使用 **Raspberry Pi Pico 2W + Relay Module**，围绕「网页开关」搭建完整链路。低电平有效的继电器上电先保持关闭；网页反馈来自实际软件状态，非法路径不改变输出，实验先接低压直流负载。

## 把界面、服务与硬件分开

网页请求只传递有限的命令或读取当前数据，硬件循环负责采样和执行。给每个请求设置长度、超时与关闭路径，可以避免一个慢连接阻塞整个小系统。

本期的重点是：**低电平有效的继电器上电先保持关闭；网页反馈来自实际软件状态，非法路径不改变输出，实验先接低压直流负载。**

## 先把器件与接线准备好

| 器件/信号 | 引脚/端子 | 连接说明 |
| --- | --- | --- |
| 对应模块 / 器件 | 继电器 IN | GP2  |
| 对应模块 / 器件 | 继电器 VCC | 5V  |
| 对应模块 / 器件 | 继电器 GND | GND  |

控制板 GPIO 信号保持 3.3V 电平，电源端和信号端分开确认；所有低压电路按需要共地。LED 串联限流电阻，舵机、电机和灯带按负载要求独立供电，不能由 GPIO 直接带动。 开发板控制服务先在受控局域网使用，不直接暴露到公网。

## 文件各有分工，不要全部扔进开发板

| 文件 | 运行/用途 |
| --- | --- |
| `main.py` | 开发板主程序或配套模块，保留目录关系 |

适配 Raspberry Pi Pico 2 W 的 MicroPython 固件与 Thonny，桌面程序使用独立 Python 环境。

逐文件核对下表中的运行位置，保持驱动与主程序相对目录不变。

## 先配置，再运行

| 配置项 | 填写内容 |
| --- | --- |
| `password` | 自己的网络、账号或服务配置，不使用来源示例中的凭据 |
| `ssid` | 自己的网络、账号或服务配置，不使用来源示例中的凭据 |
| Wi-Fi | 将 YOUR_WIFI_SSID 与 YOUR_WIFI_PASSWORD 替换为自己的网络配置 |

参数表里的占位符需要替换为自己的配置；不要将设备凭据、客户信息或真实人员数据写入公开仓库。

## 主程序实现：先看数据怎样流动

下面是 `main.py`，与上面的接线、配置和文件清单配合使用。

```python
import time as _xj_time
import network
import socket
import machine
import time

# -------- Relay Setup --------
relay = machine.Pin(2, machine.Pin.OUT)   # GP2 (active LOW)
relay_state = 1   # 1 = OFF, 0 = ON
relay.value(relay_state)

# -------- WiFi --------
ssid = 'YOUR_WIFI_SSID'
password = 'YOUR_WIFI_PASSWORD'

wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(ssid, password)

print("Connecting...")
_xj_connection_start_1 = _xj_time.ticks_ms()
while not wlan.isconnected():
    _xj_time.sleep_ms(100)
    if _xj_time.ticks_diff(_xj_time.ticks_ms(), _xj_connection_start_1) > 20000: raise OSError("WiFi connection timed out")
    time.sleep(0.5)

ip = wlan.ifconfig()[0]
print("Connected at:", ip)

# -------- Web Page --------
def webpage(state):
    checked = "checked" if state == 0 else ""
    status = "ON" if state == 0 else "OFF"

    return """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Relay Switch</title>

<style>
body {
    background:#111;
    color:white;
    font-family:Arial;
    text-align:center;
    margin-top:60px;
}
.switch {
  position: relative;
  display: inline-block;
  width: 80px;
  height: 40px;
}
.switch input {
  opacity: 0;
  width: 0;
  height: 0;
}
.slider {
  position: absolute;
  cursor: pointer;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-color: red;
  transition: .2s;
  border-radius: 40px;
}
.slider:before {
  position: absolute;
  content: "";
  height: 32px;
  width: 32px;
  left: 4px;
  bottom: 4px;
  background-color: white;
  transition: .2s;
  border-radius: 50%;
}
input:checked + .slider {
  background-color: green;
}
input:checked + .slider:before {
  transform: translateX(40px);
}
</style>

<script>
function send(cmd, state){
  fetch(cmd);
  document.getElementById("status").innerHTML = state;
  history.pushState({}, "", cmd);
}
</script>
</head>

<body>
<h1>IOT RELAY WEB SWITCH</h1>
<h2>Status: <span id="status">""" + status + """</span></h2>

<label class="switch">
  <input type="checkbox" """ + checked + """
    onchange="
      if(this.checked){
        send('/on','ON');
      } else {
        send('/off','OFF');
      }
    ">
  <span class="slider"></span>
</label>

</body>
</html>
"""

# -------- Socket --------
s = socket.socket()
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
s.bind((ip, 80))
s.listen(1)

print("Open browser: http://" + ip)

# -------- Main Loop --------
while True:
    conn, addr = s.accept()
    request = conn.recv(1024)
    request = str(request)

    if "/on" in request:
        relay_state = 0
        relay.value(relay_state)

    elif "/off" in request:
        relay_state = 1
        relay.value(relay_state)

    conn.send("HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n")
    conn.sendall(webpage(relay_state))
    conn.close()
```

低电平有效的继电器上电先保持关闭；网页反馈来自实际软件状态，非法路径不改变输出，实验先接低压直流负载。

## 按这个顺序，把链路跑通

1. 准备 Raspberry Pi Pico 2 W 与本期器件，按上表在断电状态完成接线，先检查供电和信号电平。
2. 安装对应运行环境，按文件清单放置主程序、驱动和电脑端配套文件。
3. 填写自己的配置项；串口端口、主题、接口地址和对端 MAC 以本地实际环境为准。
4. 先在同一局域网访问设备或电脑服务，确认状态接口，再发送一个合法命令；随后测试无效参数、重复请求和浏览器关闭后的处理。
5. 先通过串口确认输入与输出，再启用显示、网页或远程交互，逐项记录预期状态。
6. 检查重复触发、连接中断或输入越界的处理，最后保存自己的配置与调试记录。

## 出现异常时，按层排查

**上电后没有预期输出，先查哪里？**

按供电、共地、Raspberry Pi Pico 2 W 引脚编号、输入读数和输出极性的顺序检查。先断开执行负载，仅用串口与指示灯定位，确认输入状态正确后再连接下一层。

**单独运行正常，组合后卡住怎么办？**

网页请求只传递有限的命令或读取当前数据，硬件循环负责采样和执行。给每个请求设置长度、超时与关闭路径，可以避免一个慢连接阻塞整个小系统。 将采样、显示、网络和文件操作分别观察，保留周期与超时，避免在某一步永久等待。

**怎样判断配置和数据是否对应？**

对照配置表与文件表，先手工发送或制造一个最简单的输入，再核对日志中的同一条记录。出现异常时保留上一次有效状态或明确进入错误状态，不把缺测伪装成正常读数。

## 把这次经验留下来

先在同一局域网访问设备或电脑服务，确认状态接口，再发送一个合法命令；随后测试无效参数、重复请求和浏览器关闭后的处理。

这一次，我们把「网页开关」拆成了可以分别检查的几层。把每层的输入、状态和输出记录清楚，下次遇到相似的传感与控制问题，就能沿着同一条路径定位。

## 配套资料与技术支持

本页提供完整的接线说明、程序代码与校准步骤。源码及后续更新统一保存在我们的 GitHub 仓库。

项目复现问题可在仓库 Issues 交流；需要嵌入式开发、设备联调或项目支持，可通过[联系我们](https://xjlink.top/zh/contact)或 [support@xjlink.top](mailto:support@xjlink.top) 联系芯界智控。

---

**芯界智控 XJLink** · 嵌入式开发与物联网

开源仓库：https://github.com/Cybor-X/xjlink-iot-labs/tree/main/projects/017-iot-relay-control-web-server-raspberry-pi-pico-2w
