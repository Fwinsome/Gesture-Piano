# bbGesture

[English README](./README_EN.md)

![bbGesture](https://github.com/RealCorebb/bbGesture/blob/main/IMG/bbGesture.jpg?raw=true)

## 项目简介

`bbGesture` 是一个基于 `Microchip MGC3130` 的隔空手势传感器项目。
相比常见需要外露的光学手势方案，这套方案可将电极隐藏在外壳后方，实现更好的一体化外观，同时支持基础手势识别与位置数据输出。

## 项目包含内容

- 传感器 PCB 设计资料（原理图、Gerber、BOM）
- Arduino 示例程序（手势识别、位置输出等）
- 电脑端测试脚本
- 配套库文件

## 目录结构

- `Arduino/`：Arduino 示例工程
- `Libs/`：依赖库（基于 DFRobot_MGC3130 修改）
- `PCB/`：传感器板相关硬件资料（BOM、Gerber、原理图）
- `PC_Tools/`：电脑端 Demo 与辅助工具
- `IMG/`：项目图片

## 快速开始

1. 按 `PCB/` 中资料制作并焊接传感器板。
2. 准备 USB-I2C 桥接板（或兼容方案），确保可与 MGC3130 通讯。
3. 在 Arduino IDE 中导入 `Libs/DFRobot_MGC3130.zip`。
4. 打开 `Arduino/` 下示例，按你的硬件连接修改引脚并上传。
5. 通过串口或 `PC_Tools/` 脚本验证手势与位置数据。

## 七音钢琴功能实现

本项目已提供一个完整的“手势七音钢琴”示例，位于 `Arduino/gesture_piano_usb/`。

核心实现文件：

- `Arduino/gesture_piano_usb/gesture_piano_usb.ino`
- `Arduino/gesture_piano_usb/README.md`

实现思路：

1. 通过 `MGC3130` 读取手在空间中的 `X/Y/Z` 数据。
2. 用 `X` 轴把有效区域均分为 7 段，映射到 `1 2 3 4 5 6 7`。
3. 用 `Z_ON / Z_OFF` 构建迟滞窗口，避免“抖动触发”。
4. 当手进入有效高度时开始发声，离开有效高度时停止发声。
5. 通过 `ESP32 LEDC` 在音频引脚输出方波频率，驱动功放与扬声器。

默认音符频率（C4-B4）：

- `262, 294, 330, 349, 392, 440, 494`

关键可调参数（在 `gesture_piano_usb.ino` 顶部）：

- `X_MIN / X_MAX`：X 轴有效范围
- `Z_ON / Z_OFF`：触发与释放阈值
- `X_SMOOTHING_ALPHA`：X 轴平滑系数
- `RAW_STREAM_INTERVAL_MS`：串口原始数据输出周期

典型接线（传感器板到 ESP32）：

- `TS -> GPIO2`
- `MCLR -> GPIO4`
- `SDA -> GPIO21`
- `SCL -> GPIO22`
- `VDD -> 3V3`
- `GND -> GND`

音频输出链路（ESP32 到功放）：

- `GPIO25 -> 分压/耦合网络 -> PAM8403 L_IN`
- `PAM8403 OUT -> 扬声器`

上手步骤：

1. 在 Arduino IDE 安装 ESP32 开发板支持。
2. 导入 `Libs/DFRobot_MGC3130.zip`。
3. 上传 `Arduino/gesture_piano_usb/gesture_piano_usb.ino`。
4. 打开串口监视器（`115200`），观察 `RAW X/Y/Z` 输出。
5. 先校准 `X_MIN/X_MAX` 和 `Z_ON/Z_OFF`，再进行演奏测试。

## 硬件说明

- 核心芯片：`MGC3130`
- 通讯接口：`I2C`（并使用 `TS`/`MCLR` 等控制线）
- 推荐搭配：USB-I2C 桥接板用于上位机调试与固件参数配置

## 参考资料

- GestIC 技术简介：
  https://www.microchip.com/en-us/products/touch-and-gesture/3d-gestures/gestic-technology-basics
- MGC3130 产品页：
  https://www.microchip.com/en-us/product/mgc3130
- 官方硬件参考包（含 USB-I2C 参考设计）：
  https://ww1.microchip.com/downloads/aemDocuments/documents/OTH/ProductDocuments/BoardDesignFiles/GestICHardwareReferencesV1.0.5.zip

## 致谢

项目灵感与基础资料来自原作者开源工作，在此致谢。
如果你基于本项目二次开发，欢迎保留来源信息并分享你的改进。
