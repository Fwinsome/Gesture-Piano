# Phase 1: 输入基础收束 - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md - this log preserves the alternatives considered.

**Date:** 2026-04-15
**Phase:** 01-输入基础收束
**Areas discussed:** 主线目录, 串口协议, 稳定性取向, 校准入口

---

## 主线目录

| Option | Description | Selected |
|--------|-------------|----------|
| 继续直接在 `bbGesture-main-upload/` 上开发 | 复用现有目录，但会继续混着旧脚本和重复副本 | |
| 新建更干净的专用主线目录 | 把这次玩具钢琴真正要用的内容收拢进去 | ✓ |

**User's choice:** 接受新建一个更干净、专门面向玩具钢琴项目的主线目录  
**Notes:** 旧目录保留作参考，不再作为后续主要开发承载面。

---

## 串口协议

| Option | Description | Selected |
|--------|-------------|----------|
| 只输出原始 `X/Y/Z` | 最简协议，更多判断放到电脑端 | |
| 输出 `X/Y/Z + 激活状态 + 当前音区` | 一套协议同时服务桥接和后续调参 | ✓ |
| 再追加更多详细调试字段 | 信息更全，但会让 Phase 1 变重 | |

**User's choice:** 接受包含 `X/Y/Z + 是否激活 + 当前音区` 的协议  
**Notes:** 协议应作为稳定接口，不只是调试文本。

---

## 稳定性取向

| Option | Description | Selected |
|--------|-------------|----------|
| 偏保守稳定 | 宁可稍微钝一点，也尽量不乱触发 | ✓ |
| 偏灵敏响应 | 手感更快，但更容易抖动和误触发 | |

**User's choice:** 接受偏保守稳定的默认取向  
**Notes:** 对玩具钢琴来说，“乱响”比“稍微不够灵敏”更破坏体验。

---

## 校准入口

| Option | Description | Selected |
|--------|-------------|----------|
| Phase 1 先手工校准，Phase 4 再做 UI 调参 | 先把输入基础和参数结构定稳 | ✓ |
| 从一开始就做可视化调参界面 | 体验更完整，但会拖重当前阶段 | |

**User's choice:** 接受分步方案：Phase 1 先规范参数结构和手工校准，UI 调参放到 Phase 4  
**Notes:** 这样既不阻塞当前阶段，也不会与后续方向冲突。

---

## the agent's Discretion

- canonical 主线目录的具体命名
- 协议字段名、输出格式、输出频率
- 平滑 / 迟滞 / 防抖策略的具体实现
- 手工校准记录和默认参数管理方式

## Deferred Ideas

- Mac MIDI 输出与宿主接入
- 可视化调参 UI
- 音色切换与更完整的演示体验
