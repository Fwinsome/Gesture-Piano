# Stack Research

**Domain:** 非接触式手势玩具乐器 / Mac MIDI 控制器
**Researched:** 2026-04-15
**Confidence:** MEDIUM-HIGH

## Recommended Stack

### Core Technologies

| Technology | Version | Purpose | Why Recommended |
|------------|---------|---------|-----------------|
| ESP32 Arduino Core | 现有项目基线 | 传感器侧固件运行时 | 现有代码已经在 ESP32 方向上完成了分区发声雏形，复用成本最低 |
| `DFRobot_MGC3130` | 现有项目基线 | 读取 MGC3130 的位置与手势数据 | 当前代码已经证明这条链路可用，Microchip 官方也明确 MGC3130 支持 position tracking 与 I2C 输出流 |
| Python | 3.10+ | Mac 端串口桥接、MIDI 输出、可视化 UI | 与现有代码库的 Python 习惯一致，能快速把串口、MIDI 和界面串起来 |
| Mido | 1.3.3 | Python MIDI 消息模型与端口 API | 文档清晰，适合快速发送 `note_on` / `note_off`，也方便后续扩展 |
| python-rtmidi | 1.5.8 | 在 macOS 上通过 CoreMIDI 建立实时 MIDI I/O | 官方说明支持 macOS 的 CoreMIDI，适合作为 Mido 后端 |
| PySide6 | 6.11.0 | Mac 端跨平台桌面 UI | Qt 官方 Python 绑定，足够做轻量调参和实时状态界面 |

### Supporting Libraries

| Library | Version | Purpose | When to Use |
|---------|---------|---------|-------------|
| pyserial | 3.5 | 串口接收传感器数据 | Mac 桥接程序的基础输入层 |
| Python `dataclasses` / `unittest` | 标准库 | 状态建模与核心逻辑测试 | 用于把串口解析和音区映射做成可测试模块 |
| GarageBand / Audio MIDI Setup | macOS 系统 / 原生应用 | 测试 MIDI 输入、直接听钢琴音色 | 第一版最省心的宿主方案 |

### Development Tools

| Tool | Purpose | Notes |
|------|---------|-------|
| Arduino IDE | 上传固件、串口观察 | 当前项目已按这个路径组织 |
| Audio MIDI Setup (macOS) | 检查、测试 MIDI 设备与连接 | Apple 官方推荐的 MIDI 配置与测试入口 |
| GarageBand | 提供钢琴音色并验证演奏效果 | 先拿系统成熟音色验证交互，不急着自研音频 |

## Installation

```bash
# Mac bridge core
python3 -m pip install pyserial mido python-rtmidi PySide6
```

## Alternatives Considered

| Recommended | Alternative | When to Use Alternative |
|-------------|-------------|-------------------------|
| Python + PySide6 | Swift / SwiftUI + CoreMIDI | 如果后续要做更原生的 macOS 分发体验 |
| Mido + python-rtmidi | 直接调用 CoreMIDI 原生 API | 如果后续需要极细粒度控制或更低级调试 |
| GarageBand 作为宿主 | 自己做音色播放程序 | 当 MIDI 已经稳定、且想做一体化玩具应用时 |

## What NOT to Use

| Avoid | Why | Use Instead |
|-------|-----|-------------|
| 直接复用 `PC_Tools` 的 Win32 键鼠控制脚本 | 现有脚本是 Windows 导向，不适合 Mac MIDI 目标 | 新建独立的 Mac bridge 程序 |
| 第一版就做板载高质量钢琴合成 | 会把重点从“稳定触发”转移到“音频工程” | 先通过 MIDI 把声音交给 Mac |
| 第一版就做浏览器 WebMIDI | 浏览器权限、串口、UI 打包链路更绕 | 先做本地桌面桥接程序 |

## Stack Patterns by Variant

**如果目标是最快验证体验：**
- 用 ESP32 固件输出结构化串口数据
- Mac 端 Python 程序读串口并发送 MIDI
- 在 GarageBand 中监听虚拟/可见 MIDI 端口

**如果后期要做更完整的产品化演示：**
- 保留 MIDI 输出
- 同时加入 PySide6 可视化面板、配置保存、表面配置档案

## Version Compatibility

| Package A | Compatible With | Notes |
|-----------|-----------------|-------|
| `mido==1.3.3` | `python-rtmidi==1.5.8` | Mido 官方安装方式之一就是 `mido[ports-rtmidi]` |
| `python-rtmidi==1.5.8` | macOS CoreMIDI | PyPI 页面明确标注支持 macOS / CoreMIDI |
| `PySide6==6.11.0` | Python 3.10+ | 当前 PyPI 元数据要求 Python >=3.10 |

## Sources

- Microchip GestIC 控制器产品页 - 验证了 MGC3130 的 position tracking、I2C 输出与检测范围
- Apple Audio MIDI Setup 官方文档 - 验证了 macOS 原生支持 MIDI 设备配置与测试
- PyPI 官方项目页：`mido`、`python-rtmidi`、`pyserial`、`PySide6`
- 本地现有代码：`bbGesture-main-upload/Arduino/gesture_piano_usb/*`、`bbGesture-main-upload/PC_Tools/*`

---
*Stack research for: 非接触式手势玩具钢琴*
*Researched: 2026-04-15*
