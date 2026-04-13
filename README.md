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
