# Phase 1: 输入基础收束 - Research

**Researched:** 2026-04-15  
**Domain:** Gesture sensor firmware input pipeline and serial contract design  
**Confidence:** HIGH

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions
- 收敛一个新的、干净的 canonical 主线目录，不再继续在 `bbGesture-main-upload/` 上直接堆开发。
- Phase 1 串口输出必须包含 `X/Y/Z`、激活态（active flag）和当前音区（zone）。
- Phase 1 稳定性优先于灵敏度，先减少误触发与边界抖动。
- 校准方式在 Phase 1 采用手工参数与串口观测；可视化调参界面延后到 Phase 4。

### the agent's Discretion
- canonical 目录具体命名与组织方式。
- 串口字段名、分隔符、输出频率与日志分级。
- 平滑、迟滞、最小停留时间的组合策略与默认参数。
- 参数持久化/记录方式（在不引入 UI 的前提下）。

### Deferred Ideas (OUT OF SCOPE)
- Mac MIDI 桥接与宿主发声链路（Phase 3）。
- 可视化调参面板（Phase 4）。
- 音色切换与演示体验打磨（Phase 5）。
</user_constraints>

<architectural_responsibility_map>
## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| 主线代码目录收敛与工程边界定义 | Firmware source workspace | Documentation | 目录是开发入口，文档负责明确边界与迁移规则 |
| 传感器采样、平滑、迟滞、激活态判定 | Firmware runtime | Reference logic (Python) | 实际行为在固件，Python 用于状态机对照和快速验证 |
| 串口协议稳定化（机器可解析） | Firmware runtime | Desktop bridge (future) | 协议生产在固件，后续桥接依赖协议稳定 |
| 手工校准流程与参数表 | Documentation | Firmware constants | Phase 1 不做 UI，只能靠文档与常量协同 |
</architectural_responsibility_map>

<research_summary>
## Summary

当前代码里最成熟的输入链路在 `bbGesture-main-upload/Arduino/gesture_piano_usb/`，已经具备基本分区、平滑、迟滞和音符触发流程，同时有 `logic_reference.py` 与 `logic_reference_test.py` 可用于离线验证状态机行为。相比 `position.ino` 的纯原始输出，这条链路更接近目标产品形态，适合作为新 canonical 目录的内容来源。

主要风险不是算法不可用，而是工程边界和协议契约不稳定：工作区存在多个重复目录，且桌面脚本对串口输出依赖较脆弱。Phase 1 的最佳实践是先固定主线目录，再把串口输出分成“稳定机器协议 + 可选人类调试信息”，并通过最小可回归测试验证 `active/zone` 与迟滞策略的一致性。

**Primary recommendation:** 以 `gesture_piano_usb` 为核心抽取新主线目录，并在固件中引入单行、固定字段顺序的机器协议（含 `x,y,z,active,zone`），同时保留可关闭的调试输出。
</research_summary>

<standard_stack>
## Standard Stack

### Core
| Library | Version | Purpose | Why Standard |
|---------|---------|---------|--------------|
| Arduino + ESP32 core | workspace existing | MCU firmware runtime | 现有硬件与代码均基于该栈，迁移成本最低 |
| `DFRobot_MGC3130` | vendored zip in `Libs/` | MGC3130 传感器通信 | 已在当前项目中验证可用 |

### Supporting
| Library | Version | Purpose | When to Use |
|---------|---------|---------|-------------|
| Python 3 stdlib + `unittest` | workspace existing | 参考状态机回归测试 | 每次改动迟滞/分区逻辑时 |
| Existing serial monitor tooling | workspace existing | 人工校准观测 | 手工测边界与阈值阶段 |

### Alternatives Considered
| Instead of | Could Use | Tradeoff |
|------------|-----------|----------|
| 固件直接发自由文本日志 | 固件发固定字段协议 + 独立 debug 通道 | 前者可读但脆弱，后者可集成且可维护 |
| 在旧目录持续迭代 | 建立新的 canonical 目录 | 前者改动快但易污染，后者初期成本高但后续稳定 |
</standard_stack>

<architecture_patterns>
## Architecture Patterns

### Recommended Project Structure
```text
gesture-piano-core/
├── Arduino/
│   └── gesture_piano_core/
│       ├── gesture_piano_core.ino
│       ├── config_defaults.h
│       └── protocol_notes.md
├── tools/
│   └── logic_reference/
│       ├── logic_reference.py
│       └── logic_reference_test.py
└── docs/
    ├── calibration.md
    └── serial-protocol.md
```

### Pattern 1: Dual-channel serial output
**What:** 一条固定格式机器协议 + 一条可选 debug 日志。  
**When to use:** 需要同时支持后续桥接和人工调参。  
**Example protocol line:** `DATA x=12345 y=23456 z=54321 active=1 zone=3`

### Pattern 2: Conservative hysteresis first
**What:** 通过 `z_on/z_off` 窗口、`filtered_x` 平滑和最小停留约束优先抑制抖动。  
**When to use:** 玩具交互更重视“可预期触发”而非“极限响应速度”。

### Anti-Patterns to Avoid
- 把协议字段名/顺序当作可随手修改的日志文本。
- 在多个重复目录并行改同一逻辑，导致回归不可追踪。
- 只靠人工试弹判断稳定性，不保留回归测试输入与断言。
</architecture_patterns>

<dont_hand_roll>
## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| 传感器底层通信 | 重写 MGC3130 驱动 | 继续使用已验证的 `DFRobot_MGC3130` | 避免无收益重造轮子 |
| 状态机验证框架 | 自定义测试 runner | `logic_reference_test.py` + `unittest` | 成本低、可直接复用 |
| 复杂配置系统 | 提前做 GUI/配置数据库 | Phase 1 手工常量 + 文档化记录 | 与阶段边界一致 |

**Key insight:** Phase 1 的关键是“稳定契约”，不是“配置产品化”。  
</dont_hand_roll>

<common_pitfalls>
## Common Pitfalls

### Pitfall 1: Directory drift
**What goes wrong:** 同时在 `bbGesture-main-upload/` 与 `temp_upload_workspace/` 修改，结果主线不清。  
**How to avoid:** 明确 canonical 目录并把非主线目录标注为只读参考。

### Pitfall 2: Protocol drift
**What goes wrong:** 改日志文案导致桌面脚本解析失败。  
**How to avoid:** 定义稳定字段集合与顺序，新增字段只做向后兼容扩展。

### Pitfall 3: Over-sensitive thresholds
**What goes wrong:** 边界抖动导致频繁切区或误触发。  
**How to avoid:** 先扩大迟滞窗口，验证稳定后再逐步提高灵敏度。
</common_pitfalls>

<implementation_guidance>
## Implementation Guidance for Planning

- Plan 01 应聚焦“主线目录与边界收敛”，输出可执行迁移路径与目录约定。
- Plan 02 应聚焦“串口协议 + 稳定策略固化”，输出协议文档、固件更新和最小回归验证。
- 两个计划应顺序执行：先目录收敛，再协议固化，避免后续迁移返工。
</implementation_guidance>

---
*Research prepared for Phase 1 planning and verification flow*
