# Phase 1: 输入基础收束 - Context

**Gathered:** 2026-04-15
**Status:** Ready for planning

<domain>
## Phase Boundary

本阶段只负责收敛后续开发使用的主线代码目录，并把传感器读取、基础稳定化和串口协议整理成可以长期依赖的输入基础。Mac MIDI 输出、宿主发声、可视化界面和调参 UI 都不在本阶段实现范围内。

</domain>

<decisions>
## Implementation Decisions

### 主线目录
- **D-01:** 不继续直接在 `bbGesture-main-upload/` 上持续堆开发，而是收敛出一个更干净、专门面向“非接触式玩具钢琴”项目的主线目录。
- **D-02:** 旧代码与资料目录保留为参考来源，但新阶段工作应围绕新的 canonical 主线组织。

### 串口协议
- **D-03:** 固件对电脑端输出的协议不只发裸 `X/Y/Z`，还要固定包含“当前是否激活”和“当前音区”。
- **D-04:** 串口协议要被当作后续 Mac bridge 和调参工具的稳定接口，而不是临时调试日志。

### 稳定性取向
- **D-05:** 第一版输入层默认偏保守，优先减少误触发和音区抖动，不追求最灵敏的触发手感。
- **D-06:** 如果“灵敏”和“稳定”发生冲突，Phase 1 先站在稳定一侧。

### 校准入口
- **D-07:** Phase 1 先规范参数结构和串口观测方式，允许使用“手工调常量 / 手工记录数值”的方式做校准。
- **D-08:** 更好用的可视化调参界面放到 Phase 4，再在此基础上接入，不在 Phase 1 提前实现。

### the agent's Discretion
- 新 canonical 目录的具体命名
- 串口协议的具体字段名、分隔方式和输出频率
- 保守稳定化策略的具体实现方式，例如平滑、迟滞、最小停留时间
- 手工校准记录格式和默认参数落盘方式

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Project scope
- `.planning/PROJECT.md` - 项目目标、第一版边界和关键约束
- `.planning/REQUIREMENTS.md` - v1 需求映射，说明 Phase 1 是后续阶段输入基础
- `.planning/ROADMAP.md` - Phase 1 目标与成功标准

### Existing codebase guidance
- `.planning/codebase/STACK.md` - 现有工作区技术栈与运行环境
- `.planning/codebase/ARCHITECTURE.md` - 现有固件 / 桌面脚本 / 参考逻辑之间的结构关系
- `.planning/codebase/STRUCTURE.md` - 现有重复目录与主线候选位置
- `.planning/codebase/CONCERNS.md` - 重复工作区、硬编码参数、串口契约脆弱性等风险

### Existing implementation references
- `bbGesture-main-upload/Arduino/gesture_piano_usb/gesture_piano_usb.ino` - 当前最接近目标玩法的固件实现
- `bbGesture-main-upload/Arduino/gesture_piano_usb/logic_reference.py` - 现有分区/迟滞状态机参考实现
- `bbGesture-main-upload/Arduino/gesture_piano_usb/README.md` - 当前手工校准方法与参数含义
- `bbGesture-main-upload/Arduino/position/position.ino` - 最简原始 `X/Y/Z` 输出参考

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `bbGesture-main-upload/Arduino/gesture_piano_usb/gesture_piano_usb.ino`: 已经具备分区、平滑和迟滞逻辑，是 Phase 1 最重要的参考来源
- `bbGesture-main-upload/Arduino/gesture_piano_usb/logic_reference.py`: 可复用为协议和状态机设计的对照实现
- `bbGesture-main-upload/Arduino/position/position.ino`: 适合作为原始输入观测和协议收敛起点

### Established Patterns
- 现有较新的传感器钢琴逻辑倾向于把状态计算拆成小函数，并显式保存 `filteredX/currentZone/isActive`
- 当前代码里的校准参数是硬编码常量，说明“参数结构先行、UI 后补”与现有路径兼容
- 串口输出目前同时承担调试和集成职责，因此需要在本阶段把“可读日志”和“稳定协议”边界分清

### Integration Points
- Phase 1 的输出将直接喂给后续 Mac bridge，因此协议格式必须从现在开始稳定
- 新 canonical 目录需要保留与现有 MGC3130 库、ESP32 接线和已有逻辑参考的连接关系

</code_context>

<specifics>
## Specific Ideas

- 主线开发不再继续直接依附 `bbGesture-main-upload/`，而是抽出更干净的玩具钢琴主线
- 串口协议从一开始就为后续 Mac bridge 和调参准备，而不是只给人眼看
- Phase 1 明确接受“先手工校准，再在后续阶段做 UI 调参”的分步策略

</specifics>

<deferred>
## Deferred Ideas

- Mac MIDI 输出与宿主音色链路 - Phase 3
- 可视化调参界面 - Phase 4
- 音色切换与演示体验打磨 - Phase 5

</deferred>

---
*Phase: 01-input-foundation*
*Context gathered: 2026-04-15*
