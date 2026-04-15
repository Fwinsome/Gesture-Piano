# Architecture Research

**Domain:** 非接触式传感器到 Mac MIDI 的交互乐器
**Researched:** 2026-04-15
**Confidence:** HIGH

## Standard Architecture

### System Overview

```text
手指悬停
    ->
MGC3130 传感器 + 电极板
    ->
ESP32 / 传感器固件
    -> 结构化串口数据
Mac 桥接程序
    -> 一路做实时可视化
    -> 一路发出 MIDI note on/off
GarageBand / 其他 MIDI 宿主
    ->
钢琴或其他音色
```

### Component Responsibilities

| Component | Responsibility | Typical Implementation |
|-----------|----------------|------------------------|
| 传感器固件 | 采集 X/Y/Z、做基础滤波、输出稳定串口数据 | Arduino / ESP32 sketch |
| 串口桥接层 | 解析串口、维护当前音区状态、决定 note on/off | Python service layer |
| MIDI 输出层 | 向 macOS 提供可用 MIDI 输出端口 | `mido` + `python-rtmidi` |
| 可视化界面 | 显示连接状态、当前音区、阈值与调参结果 | PySide6 UI |
| 宿主音色层 | 负责真实发声 | GarageBand / 其他 CoreMIDI 兼容应用 |

## Recommended Project Structure

```text
<canonical-project>/
├── firmware/                  # 传感器侧固件
│   ├── sensor_reader/         # 读取与归一化输出
│   └── calibration_notes/     # 校准说明或默认参数
├── mac_bridge/                # Mac 桥接主程序
│   ├── serial_io.py           # 串口读取
│   ├── note_mapper.py         # 音区与状态机
│   ├── midi_out.py            # MIDI 发送
│   ├── models.py              # 数据结构
│   └── ui/                    # PySide6 界面
├── tests/                     # 桥接层单元测试
└── docs/                      # 连接与使用说明
```

### Structure Rationale

- **firmware/**：把传感器逻辑与桌面逻辑彻底分开，避免继续把 Mac 方案塞进旧 `PC_Tools`
- **mac_bridge/**：串口、状态机、MIDI、UI 分层，后面换 UI 或换 MIDI 实现都更容易
- **tests/**：桥接层是最适合自动化测试的部分，尤其是 note on/off 状态机

## Architectural Patterns

### Pattern 1: Structured Serial Protocol

**What:** 固件输出稳定、可解析的结构化行文本，而不是纯调试日志  
**When to use:** 需要让桌面程序长期依赖固件输出时  
**Trade-offs:** 实现简单，但必须严格保持向后兼容

**Example:**
```text
X:31234 Y:28000 Z:47800 ACTIVE:1
```

### Pattern 2: Explicit Note State Machine

**What:** 桥接层维护“当前是否在发音、当前音区是什么”，只在状态变化时发 MIDI  
**When to use:** 任何悬停式乐器交互  
**Trade-offs:** 比“每次循环都发送”复杂一点，但能避免卡音和抖动

### Pattern 3: UI as Observer, Not Controller

**What:** UI 订阅桥接层状态，而不是自己直接决定 note on/off  
**When to use:** 需要可视化但不希望 UI 改变实时行为  
**Trade-offs:** 分层更清晰，调试更稳

## Data Flow

### Request Flow

```text
Hand hover
    -> firmware reads sensor packet
    -> firmware emits normalized serial line
    -> Mac bridge parses packet
    -> note mapper computes zone / active state
    -> MIDI out sends note_on or note_off
    -> UI reflects current state
```

### State Management

```text
Serial sample
    -> Parsed sample model
    -> Hover/zone state machine
    -> Current note state
    -> { MIDI event, UI update }
```

### Key Data Flows

1. **演奏流:** 手指位置 -> 音区映射 -> MIDI 输出
2. **调参流:** 新阈值 -> 状态机更新 -> 即时可视化反馈

## Scaling Considerations

| Scale | Architecture Adjustments |
|-------|--------------------------|
| 单设备单用户 | 单进程桥接程序就够 |
| 多表面 / 多配置档 | 需要配置持久化与 profile 切换 |
| 更复杂演奏模式 | 需要更细粒度状态机和更高采样/滤波策略 |

### Scaling Priorities

1. **First bottleneck:** 误触发和抖动，而不是性能本身
2. **Second bottleneck:** 串口协议演进与参数管理混乱

## Anti-Patterns

### Anti-Pattern 1: 固件和桌面逻辑混成一个实验脚本

**What people do:** 一边改串口输出，一边让桌面脚本硬编码解析  
**Why it's wrong:** 一改输出就会把桌面链路打断  
**Do this instead:** 先定义稳定串口协议，再让桥接程序围绕协议实现

### Anti-Pattern 2: UI 直接驱动 MIDI 逻辑

**What people do:** 把“当前区块判断”和“画界面”写在一个界面定时器里  
**Why it's wrong:** UI 卡顿会直接影响音符触发  
**Do this instead:** 用独立状态机，UI 只观察

## Integration Points

### External Services

| Service | Integration Pattern | Notes |
|---------|---------------------|-------|
| MGC3130 | I2C + 控制脚 | 已有代码基础 |
| CoreMIDI / macOS MIDI 栈 | `python-rtmidi` backend | 先通过 Audio MIDI Setup 和 GarageBand 验证 |
| GarageBand | MIDI 宿主 | 作为第一版默认音色输出端 |

### Internal Boundaries

| Boundary | Communication | Notes |
|----------|---------------|-------|
| firmware -> mac_bridge | serial text protocol | 必须稳定、可测试 |
| note_mapper -> midi_out | typed events | 只在状态变化时发 |
| state core -> UI | observer / signal | UI 不参与实时决策 |

## Sources

- 本地现有 `gesture_piano_usb` 结构
- Apple MIDI 配置与测试官方文档
- Microchip MGC3130 / GestIC 能力说明

---
*Architecture research for: 非接触式手势玩具钢琴*
*Researched: 2026-04-15*
