# 非接触式少按键玩具钢琴

## What This Is

这是一个基于现有手势传感器代码库继续演化的非接触式玩具钢琴项目。用户把手指悬停在传感器上方的不同区域，不需要触碰平面，就可以像在“空气钢琴”上一样触发对应音符；第一版以连接 Mac 发出 MIDI 音符为主，并配一个简单的可视化界面用于显示当前触发区域和后续调参。

## Core Value

用户只靠手指在传感器上方悬停，就能稳定、直观地触发对应音符，并在 Mac 上听到清晰可用的钢琴声。

## Requirements

### Validated

- [x] 现有硬件和代码已经可以稳定读取 MGC3130 的手势与位置数据 - existing codebase
- [x] 现有代码已经能把空间位置映射成离散区域并驱动持续发声逻辑 - existing codebase
- [x] 现有桌面侧代码已经具备串口读取和主机侧交互能力 - existing codebase

### Active

- [ ] 将现有手势传感器能力收敛成一个面向玩具钢琴场景的 5 音区单音交互
- [ ] 采用“悬停即发声，离开即停止”的非接触式演奏方式
- [ ] 通过连接 Mac 输出 MIDI 音符，优先支持钢琴音色
- [ ] 提供一个简单的电脑端可视化界面，显示当前激活音区并为后续调参留出口
- [ ] 优先做到“稳定连接 Mac 并发出 5 个音”，同时尽量减少误触发

### Out of Scope

- 手机优先适配 - 第一版先聚焦 Mac，减少平台变量
- 多指同时识别与和弦 - 第一版先做单音，优先把稳定性做出来
- 完整钢琴键盘体验 - 本项目定位是简化版玩具，不追求接近全键盘
- 必须藏在桌面或某种固定平面下方 - 重点是非接触式体验，不强绑定具体摆放方式
- 板载高保真音频合成 - 第一版把声音质量交给 Mac 侧 MIDI 宿主

## Context

当前工作区已经包含一套围绕 MGC3130 手势传感器展开的 brownfield 代码与资料：

- Arduino 示例已验证基础手势识别、XYZ 位置输出、基于区域的持续发声、以及带 LED/GIF 反馈的互动玩法
- `gesture_piano_usb` 已经提供了“位置分区 -> 持续发声”的雏形，并且有一份纯 Python 参考逻辑与本地单元测试
- 桌面端已有串口消费能力，但现有 `PC_Tools` 更偏 Windows 控制脚本，不适合作为 Mac 侧最终方案直接复用
- 工作区中存在多个近似重复的源码副本，因此后续开发需要先收敛“哪一份是主线”

这个项目的产品定位不是专业乐器，而是一个有趣、直观、容易演示的交互玩具。体验上更重视“悬停就响、音区明确、少误触发”，而不是音域复杂度或高阶演奏技巧。

## Constraints

- **Platform**: 第一版目标电脑端是 Mac - 因为用户明确希望先在 Mac 上完成连接和发声
- **Interaction**: 必须是非接触式悬停触发 - 这是项目定义本身
- **Scope**: 第一版只做 5 个音区、单音 - 控制复杂度，优先验证核心体验
- **Audio Architecture**: 第一版使用 MIDI 方案 - 便于获得更像钢琴的声音，也方便后续切换音色
- **Stability**: 稳定发出 5 个音优先于功能扩展 - 误触发会直接破坏玩具体验
- **Codebase Reality**: 现有代码库带有重复目录和不完整 git 元数据 - 开发前需要明确主线目录并谨慎移动文件

## Key Decisions

| Decision | Rationale | Outcome |
|----------|-----------|---------|
| 第一版从 5 个音区开始 | 比 7 音区更容易先做稳，也更适合验证交互体验 | - Pending |
| 第一版只支持单音 | 避免多指识别和和弦逻辑带来的复杂度 | - Pending |
| 采用“悬停即发声，离开即停止” | 最符合“空气钢琴 / 玩具钢琴”的直觉玩法 | - Pending |
| 电脑端优先支持 Mac | 用户当前主要使用 Mac，希望先打通这一链路 | - Pending |
| 发声方案采用 MIDI | 更容易获得钢琴音色，并支持后续音色扩展 | - Pending |
| 需要简单可视化界面 | 既帮助演示，也为阈值和区域调试提供反馈 | - Pending |

## Evolution

This document evolves at phase transitions and milestone boundaries.

**After each phase transition** (via `$gsd-transition`):
1. Requirements invalidated? -> Move to Out of Scope with reason
2. Requirements validated? -> Move to Validated with phase reference
3. New requirements emerged? -> Add to Active
4. Decisions to log? -> Add to Key Decisions
5. "What This Is" still accurate? -> Update if drifted

**After each milestone** (via `$gsd-complete-milestone`):
1. Full review of all sections
2. Core Value check -> still the right priority?
3. Audit Out of Scope -> reasons still valid?
4. Update Context with current state

---
*Last updated: 2026-04-15 after initialization*
