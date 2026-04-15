# Project Research Summary

**Project:** 非接触式少按键玩具钢琴
**Domain:** 基于手势传感器的非接触式 MIDI 玩具乐器
**Researched:** 2026-04-15
**Confidence:** HIGH

## Executive Summary

这不是一个“从零开始发明电子乐器”的项目，而是一条非常明确的产品化收束路径：利用现有 MGC3130 + ESP32 代码，把已经证明可行的位置分区能力，整理成一个对 Mac 输出 MIDI 的非接触式玩具钢琴。最推荐的方案不是先在板子上合成钢琴声，也不是先做多指，而是先把 `传感器固件 -> 结构化串口 -> Mac 桥接 -> MIDI -> GarageBand` 这条主链路做稳。

研究结果也说明，第一版成功与否的关键不在“音色够不够高级”，而在“悬停判定是否稳定、音区边界是否清楚、断线或离开时是否能可靠 stop”。因此路线图应该先聚焦串口协议、状态机和 MIDI 链路，再做可视化与校准，最后才扩展体验层能力。

## Key Findings

### Recommended Stack

最适合这个项目的技术路径是沿用现有 ESP32 / Arduino 传感器端，再用 Python 在 Mac 上完成桥接。这样既能继承当前代码库里的分区和串口经验，也能快速接入成熟 MIDI 生态。

**Core technologies:**
- ESP32 Arduino + `DFRobot_MGC3130`：读取传感器并输出稳定位置数据
- `pyserial`：在 Mac 端读取串口
- `mido` + `python-rtmidi`：把状态变化转成标准 MIDI 事件
- PySide6：做一个轻量可视化界面和调参入口
- GarageBand：第一版默认钢琴音色宿主

### Expected Features

**Must have (table stakes):**
- 5 个稳定音区
- 悬停 note on / 离开 note off
- Mac 可识别的 MIDI 输出
- 当前音区实时可视化
- 可调阈值

**Should have (competitive):**
- 后续可切换不同音色
- 可保存不同摆放方式 / 表面的校准配置

**Defer (v2+):**
- 多指和弦
- 更多音区
- 自研音色播放

### Architecture Approach

建议把项目拆成三段：固件侧负责输出稳定且结构化的位置数据；Mac bridge 负责解析、状态机和 MIDI 输出；UI 只做观察与调参，不直接决定音符。这样既最符合实时交互系统的常见做法，也最容易调试。

**Major components:**
1. 传感器固件 - 采集、滤波、输出统一串口协议
2. Mac bridge - 串口解析、音区映射、MIDI note 状态机
3. 可视化界面 - 连接状态、当前音区、阈值调参

### Critical Pitfalls

1. **阈值漂移导致误触发** - 必须早做校准和迟滞窗口
2. **串口输出只是调试日志** - 必须定义稳定协议
3. **Note Off 丢失导致卡音** - 桥接层要统一做清理和超时保护
4. **过早追求完整钢琴体验** - 第一版必须守住 5 音区单音边界

## Implications for Roadmap

Based on research, suggested phase structure:

### Phase 1: 稳定传感器输出
**Rationale:** 没有稳定输入，后面全部都会漂
**Delivers:** 结构化串口协议、基础滤波、5 音区与悬停判定基线
**Addresses:** 5 音区、低误触发
**Avoids:** 阈值漂移、协议脆弱

### Phase 2: Mac MIDI 桥接
**Rationale:** 核心成功标准是“Mac 能稳定发出 5 个音”
**Delivers:** 串口桥接、note on/off 状态机、MIDI 输出
**Uses:** `pyserial`、`mido`、`python-rtmidi`
**Implements:** 桥接与实时事件层

### Phase 3: 可视化与校准
**Rationale:** 只有看得见当前状态，才能有效调到“不乱触发”
**Delivers:** 实时音区高亮、连接状态、阈值调参入口
**Implements:** UI 层与基础配置保存

### Phase 4: 演示体验打磨
**Rationale:** 在主链路稳定后再做使用体验优化
**Delivers:** GarageBand 使用说明、音色切换、基础使用文档

### Phase Ordering Rationale

- 先输入、后输出、再可视化，是这类交互系统最稳的排序
- 可视化必须建立在 MIDI 主链路已经成立的前提下
- 音色和扩展功能应该在主链路稳定之后再上

### Research Flags

Phases likely needing deeper research during planning:
- **Phase 2:** Mac 侧虚拟 / 可见 MIDI 端口的具体实现细节
- **Phase 3:** 参数保存形式和 UI 调参体验的最佳取舍

Phases with standard patterns (skip research-phase if needed):
- **Phase 1:** 传感器采样、平滑、迟滞和结构化串口输出，模式相对明确

## Confidence Assessment

| Area | Confidence | Notes |
|------|------------|-------|
| Stack | HIGH | 现有代码 + 官方 MIDI / MGC3130 资料共同支持 |
| Features | HIGH | 用户目标和 MVP 边界已经很清楚 |
| Architecture | HIGH | 典型的传感器桥接到 MIDI 的分层方式 |
| Pitfalls | HIGH | 多数风险直接来自当前代码现实和交互本质 |

**Overall confidence:** HIGH

### Gaps to Address

- Mac 端最终是创建虚拟 MIDI 端口还是直接发往可见输出端口，需要在规划时细化
- 哪些表面 / 摆放方式算第一版支持范围，需要在需求阶段写明确

## Sources

### Primary (HIGH confidence)
- Microchip GestIC / MGC3130 官方产品资料
- Apple Audio MIDI Setup 官方文档
- PyPI 官方项目页：`mido`、`python-rtmidi`、`pyserial`、`PySide6`
- 本地 `gesture_piano_usb` 和相关代码

### Secondary (MEDIUM confidence)
- 对现有代码库结构和未来重构方向的工程推断

---
*Research completed: 2026-04-15*
*Ready for roadmap: yes*
