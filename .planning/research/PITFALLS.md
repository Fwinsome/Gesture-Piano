# Pitfalls Research

**Domain:** 非接触式手势乐器 / Mac MIDI 桥接
**Researched:** 2026-04-15
**Confidence:** HIGH

## Critical Pitfalls

### Pitfall 1: 阈值漂移导致误触发

**What goes wrong:**  
手指没想弹也会响，或者离开后音符还粘着不放。

**Why it happens:**  
不同表面材质、摆放高度、环境噪声和人体距离都会改变 X/Z 数据分布，但代码里常把阈值写死。

**How to avoid:**  
从一开始就把“校准”和“迟滞窗口”作为系统能力，而不是临时常量。

**Warning signs:**  
- 静止时也频繁进出激活状态
- 同一位置重复测试结果差异很大
- 左右边界很难稳定复现

**Phase to address:**  
Phase 1（固件协议与状态机基础）

---

### Pitfall 2: 串口输出只是调试文本，无法稳定作为协议

**What goes wrong:**  
桌面端一改解析就坏，或者固件为了方便调试改了一句文本，Mac 端立刻失效。

**Why it happens:**  
实验阶段常直接拿 `Serial.println()` 日志当系统接口。

**How to avoid:**  
定义一个稳定、字段固定的串口协议；调试信息与协议数据分开。

**Warning signs:**  
- 桌面程序靠字符串全等判断
- 同一份固件有多种不同输出格式
- 没有协议样例或解析测试

**Phase to address:**  
Phase 1

---

### Pitfall 3: 过早追求“像真正钢琴”

**What goes wrong:**  
项目把大量时间花在音色、和弦、力度、复杂演奏，而核心的非接触触发还不稳。

**Why it happens:**  
“钢琴”这个词会自然让人联想到完整乐器体验。

**How to avoid:**  
把第一版定义严格锁在“5 音区、单音、悬停、Mac MIDI、可视化”。

**Warning signs:**  
- 还没稳定 note on/off，就开始讨论高低八度
- 想同时做自研音色和 MIDI
- 想第一版兼顾手机、Mac、多平台

**Phase to address:**  
Phase 0/需求定义 与 Phase 2

---

### Pitfall 4: Note Off 丢失导致卡音

**What goes wrong:**  
Mac 端会出现长按不松的音，必须手动停掉。

**Why it happens:**  
状态机没有处理串口断开、窗口切换、异常退出、边界抖动等情况。

**How to avoid:**  
桥接层必须有显式“当前音符状态”，并在断连、超时、退出时强制发送 `note_off`。

**Warning signs:**  
- 断开串口后宿主还在持续响
- 快速移动时会偶发卡音
- 桥接程序没有统一清理逻辑

**Phase to address:**  
Phase 2（Mac bridge + MIDI）

---

### Pitfall 5: 过早宣称“任何平面都能弹”

**What goes wrong:**  
一旦换了桌面厚度或材质，体验大幅下降，导致演示预期落空。

**Why it happens:**  
这个卖点很吸引人，但工程上高度依赖具体环境。

**How to avoid:**  
先把宣传语和验收标准限制在“常见摆放场景下可用”，逐步扩展表面兼容性。

**Warning signs:**  
- 同一套参数在木桌、塑料板、亚克力上表现完全不同
- 需要频繁手工改阈值

**Phase to address:**  
Phase 3（校准与可视化）

## Technical Debt Patterns

| Shortcut | Immediate Benefit | Long-term Cost | When Acceptable |
|----------|-------------------|----------------|-----------------|
| 直接把阈值写死在固件里 | 很快跑通演示 | 环境一变就难维护 | 仅 PoC 阶段短期接受 |
| 用调试日志充当协议 | 上手快 | 桥接层极脆弱 | 最多第一天试验 |
| 继续往旧 `PC_Tools` 上堆 Mac 逻辑 | 省新建目录 | 平台耦合越来越乱 | 不推荐 |

## Integration Gotchas

| Integration | Common Mistake | Correct Approach |
|-------------|----------------|------------------|
| Mac MIDI | 只看程序里“发送成功”，不去系统里验证 | 用 Audio MIDI Setup / GarageBand 实测可见与可响 |
| 串口 | 只在理想波特率/端口下测试 | 加入端口选择、断线恢复、超时处理 |
| 宿主音色 | 以为 MIDI 通了就一定会发声 | 明确区分“MIDI 可见”和“宿主音轨已监听” |

## Performance Traps

| Trap | Symptoms | Prevention | When It Breaks |
|------|----------|------------|----------------|
| 高频抖动直接映射音区 | 边界附近疯狂跳音 | 平滑 + 迟滞 + 最小状态停留时间 | 一接近边界就出现 |
| UI 主线程处理串口和 MIDI | 界面卡顿时音也乱 | 串口/MIDI 状态逻辑独立于 UI | 一有复杂界面刷新就明显 |

## Security / Safety Mistakes

| Mistake | Risk | Prevention |
|---------|------|------------|
| 没有退出清理音符 | 会造成宿主持续发声 | 程序退出和断线时统一发送 note_off |
| 没有把调参与用户操作分层 | 调参时误触发大量音符 | 提供明显的“测试模式 / 演奏模式”区分 |

## UX Pitfalls

| Pitfall | User Impact | Better Approach |
|---------|-------------|-----------------|
| 音区没有可视化反馈 | 用户不知道自己到底落在哪个区 | 实时高亮当前音区 |
| 触发门槛太敏感 | 玩两下就觉得“乱响” | 先偏保守，宁可稍钝也别乱触发 |
| 没有校准指引 | 第一次连接就容易失败 | 提供最小校准流程和默认推荐值 |

## "Looks Done But Isn't" Checklist

- [ ] **MIDI 输出：** 程序里能发消息不等于 Mac 宿主可用 - verify Audio MIDI Setup / GarageBand 都能识别
- [ ] **音区映射：** 能响 5 个音不等于边界稳定 - verify 边界处不会连续跳音
- [ ] **断线恢复：** 串口能连上不等于不会卡音 - verify 断线和退出会清音
- [ ] **可视化：** 能显示区域不等于能调试 - verify 阈值变化会即时反映到状态判断

## Recovery Strategies

| Pitfall | Recovery Cost | Recovery Steps |
|---------|---------------|----------------|
| 阈值漂移 | MEDIUM | 回到校准模式，记录当前表面的 X/Z 分布，重设参数 |
| 串口协议不稳定 | MEDIUM | 冻结协议字段，补解析测试，分离调试日志 |
| 卡音 | LOW-MEDIUM | 在桥接层添加全局 note_off 清理和超时保护 |

## Pitfall-to-Phase Mapping

| Pitfall | Prevention Phase | Verification |
|---------|------------------|--------------|
| 阈值漂移导致误触发 | Phase 1 | 静置不乱响，重复悬停可复现 |
| 串口输出不稳定 | Phase 1 | 固件输出样例固定，解析测试通过 |
| 卡音 | Phase 2 | 断线 / 退出 / 快速切换后没有残留音 |
| 过早追求复杂功能 | Phase 0-2 | 路线图仍聚焦 5 音区单音 |
| 过度承诺“任何平面” | Phase 3 | 文档和 UI 中明确支持场景与校准限制 |

## Sources

- 用户需求和优先级
- 本地现有代码中的已知问题模式
- Apple 官方 MIDI 测试流程
- Microchip GestIC / MGC3130 官方能力说明

---
*Pitfalls research for: 非接触式手势玩具钢琴*
*Researched: 2026-04-15*
