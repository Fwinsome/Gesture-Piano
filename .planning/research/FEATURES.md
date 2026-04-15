# Feature Research

**Domain:** 非接触式玩具钢琴 / 手势 MIDI 控制器
**Researched:** 2026-04-15
**Confidence:** HIGH

## Feature Landscape

### Table Stakes (Users Expect These)

| Feature | Why Expected | Complexity | Notes |
|---------|--------------|------------|-------|
| 固定音区映射 | 没有明确音区就不像“钢琴” | LOW | 第一版直接做 5 个区域最合适 |
| 悬停即发声、离开即停 | 这是非接触式乐器最直观的反馈 | MEDIUM | 需要稳定的 Z 阈值和迟滞窗口 |
| 低误触发 | 玩具也必须“基本可控” | MEDIUM | 比音色华丽更影响体验 |
| Mac 端可被识别为可用 MIDI 输入 | 没有这一步就接不上钢琴音色 | MEDIUM | 必须能在 Audio MIDI Setup / 宿主中验证 |
| 实时可视化当前音区 | 用户需要知道系统“理解了什么” | LOW | 也是调参入口 |

### Differentiators (Competitive Advantage)

| Feature | Value Proposition | Complexity | Notes |
|---------|-------------------|------------|-------|
| 可隔着任意常见平面做演示 | 强化“空气钢琴”惊喜感 | MEDIUM | 但第一版不要承诺所有材质都稳定 |
| 音色可切换 | 从钢琴扩展到别的乐器，玩具感更强 | LOW-MEDIUM | 走 MIDI 之后后续扩展最方便 |
| 可保存校准参数 / 表面配置档 | 换表面和摆放方式时更容易复用 | MEDIUM | 适合 v1.x |
| 可视化调试面板 | 让项目既能玩又能调 | MEDIUM | 对后续维护很值 |

### Anti-Features (Commonly Requested, Often Problematic)

| Feature | Why Requested | Why Problematic | Alternative |
|---------|---------------|-----------------|-------------|
| 第一版就做多指和弦 | 听起来更像“真钢琴” | 会把识别稳定性和状态管理复杂度大幅拉高 | 先单音，把音区和门限做稳 |
| 第一版就追求“任何平面都完美可用” | 听起来很酷 | 不同材质、厚度、噪声环境差异大 | 先验证少数常见场景，逐步扩展 |
| 自研高质量钢琴合成 | 想做一体化成品 | 会偏离核心问题：非接触稳定触发 | 先用 MIDI + GarageBand |

## Feature Dependencies

```text
稳定的串口位置流
    -> requires -> 音区划分逻辑
                     -> requires -> 悬停/离开判定
                                      -> requires -> MIDI note on/off 输出

可视化界面
    -> enhances -> 校准与调试
    -> enhances -> 用户理解当前音区

音色切换
    -> requires -> MIDI 链路先稳定

多指 / 和弦
    -> conflicts -> 第一版的低复杂度目标
```

### Dependency Notes

- **音区划分 requires 稳定位置流：** 没有干净的 X/Z 数据，就无法可靠映射音区
- **MIDI 输出 requires 悬停判定：** 必须清晰区分什么时候发 `note_on`、什么时候发 `note_off`
- **可视化 enhances 校准：** 一旦触发错位，界面会比串口文本更容易发现问题

## MVP Definition

### Launch With (v1)

- [ ] 5 个固定音区 - 足够像玩具钢琴，又比 7 音区更容易先做稳
- [ ] 单音悬停发声 - 核心交互必须成立
- [ ] Mac 端 MIDI 输出 - 让钢琴音色快速落地
- [ ] 简单实时可视化 - 显示当前区域 / 连接状态 / 基础调参
- [ ] 可手动调节核心阈值 - 否则不同摆放环境很难用

### Add After Validation (v1.x)

- [ ] 音色切换 - 当 MIDI 链路稳定后马上就有价值
- [ ] 多套校准配置 - 当你开始在不同表面或不同摆放方式下试玩
- [ ] 更细的区域边界可视化 / 热区调试 - 当误触发定位成为主要问题

### Future Consideration (v2+)

- [ ] 7 音区或更多音区 - 等第一版交互稳定后再扩展
- [ ] 双手 / 多指 / 和弦 - 需要更复杂的识别模型
- [ ] 更独立的一体化桌面应用 - 当你不想依赖 GarageBand 时再做

## Feature Prioritization Matrix

| Feature | User Value | Implementation Cost | Priority |
|---------|------------|---------------------|----------|
| 5 音区映射 | HIGH | LOW | P1 |
| 悬停 note on/off | HIGH | MEDIUM | P1 |
| Mac MIDI 输出 | HIGH | MEDIUM | P1 |
| 实时可视化状态 | HIGH | MEDIUM | P1 |
| 阈值可调 | HIGH | MEDIUM | P1 |
| 音色切换 | MEDIUM | LOW | P2 |
| 校准配置保存 | MEDIUM | MEDIUM | P2 |
| 多指和弦 | MEDIUM | HIGH | P3 |

## Competitor / Analogy Feature Analysis

| Feature | 常见 MIDI 键盘 | 常见空气手势玩具 | Our Approach |
|---------|----------------|------------------|--------------|
| 发声方式 | 直接 MIDI | 常是内置电子音 | 先走 MIDI，兼顾音色质量与灵活性 |
| 交互反馈 | 实体键位明确 | 常靠灯或单纯声音 | 加一个简单可视化界面补足“看见系统理解” |
| 校准 | 很少需要 | 经常隐藏且不好调 | 把调参作为显式能力保留出来 |

## Sources

- 用户明确需求与约束
- 现有 `gesture_piano_usb` 雏形
- Mac MIDI 官方配置 / 测试路径
- 现有工作区中的串口和位置读取能力

---
*Feature research for: 非接触式手势玩具钢琴*
*Researched: 2026-04-15*
