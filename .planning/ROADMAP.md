# Roadmap: 非接触式少按键玩具钢琴

## Overview

这条路线从现有手势传感器代码库出发，先把传感器输入和串口协议稳定下来，再接入 Mac MIDI，让 5 个音区能可靠发声，随后补上实时可视化与调参能力，最后再把首次连接和演示体验打磨到“可以拿给别人玩”的程度。

## Phases

**Phase Numbering:**
- Integer phases (1, 2, 3): Planned milestone work
- Decimal phases (2.1, 2.2): Urgent insertions (marked with INSERTED)

- [ ] **Phase 1: 输入基础收束** - 选定主线代码并把传感器输出整理成稳定可解析的协议
- [ ] **Phase 2: 五音区单音交互** - 实现 5 音区、单音、悬停即发声的核心玩法
- [ ] **Phase 3: Mac MIDI 桥接** - 让 Mac 宿主稳定收到 5 个音的 MIDI 事件
- [ ] **Phase 4: 可视化与调参** - 提供连接状态、当前音区显示和核心参数调节
- [ ] **Phase 5: 首次跑通与演示打磨** - 完成 Mac 端首次使用路径和演示体验收尾

## Phase Details

### Phase 1: 输入基础收束
**Goal**: 选定后续开发使用的主线目录，稳定传感器读取、滤波与串口协议，为后续 Mac 桥接提供可靠输入
**Depends on**: Nothing (first phase)
**Requirements**: []
**Success Criteria** (what must be TRUE):
1. 团队可以明确后续开发基于哪一份主线代码目录继续进行
2. 固件会输出固定字段、可长期依赖的结构化串口数据
3. 在静置和重复测试下，输入数据足够稳定，能支撑后续音区映射
**Plans**: 2 plans

Plans:
- [ ] 01-01: 收敛主线目录、整理现有固件与桌面脚本边界
- [ ] 01-02: 固化串口输出协议与基础滤波 / 迟滞策略

### Phase 2: 五音区单音交互
**Goal**: 在传感器侧或桥接核心逻辑中实现 5 音区、单音、悬停触发、离开停止的稳定交互
**Depends on**: Phase 1
**Requirements**: [PLAY-01, PLAY-02, PLAY-03, PLAY-04, PLAY-05]
**Success Criteria** (what must be TRUE):
1. 用户把手指放到 5 个不同区域上方时，每个区域都会触发明确不同的目标音符
2. 用户移动手指时，系统始终保持单音，不会同时触发多个音
3. 用户稳定悬停时，不会在边界附近持续乱跳或抖动切音
4. 用户离开有效范围或失去跟踪时，音符会停止
**Plans**: 3 plans

Plans:
- [ ] 02-01: 设计并实现 5 音区映射与单音状态机
- [ ] 02-02: 调整悬停 / 离开门限、边界平滑与迟滞
- [ ] 02-03: 为核心状态机补本地可重复测试

### Phase 3: Mac MIDI 桥接
**Goal**: 建立 Mac 桌面桥接程序，把传感器状态转换成稳定的 MIDI 输入
**Depends on**: Phase 2
**Requirements**: [MIDI-01, MIDI-02, MIDI-03]
**Success Criteria** (what must be TRUE):
1. 用户可以在 Mac 上看到并连接可用的 MIDI 输出 / 链路
2. 宿主软件会收到与 5 个音区对应的标准 `note_on` / `note_off`
3. 断开连接、退出程序或异常中断时，不会留下卡住的音
**Plans**: 3 plans

Plans:
- [ ] 03-01: 建立串口读取与消息解析层
- [ ] 03-02: 建立 MIDI 输出层并映射 5 个音区到音符
- [ ] 03-03: 补齐断线、退出与异常清理逻辑

### Phase 4: 可视化与调参
**Goal**: 提供简单界面，让用户能看见当前状态并调整核心参数
**Depends on**: Phase 3
**Requirements**: [VIS-01, VIS-02, CAL-01, CAL-02]
**Success Criteria** (what must be TRUE):
1. 用户可以看见当前连接状态是否正常
2. 用户可以实时看见当前激活音区
3. 用户可以不改源码就调整关键参数
4. 用户调参之后能立刻通过界面和发声验证效果
**Plans**: 2 plans

Plans:
- [ ] 04-01: 构建轻量可视化界面与实时状态展示
- [ ] 04-02: 接入关键参数调节与即时反馈

### Phase 5: 首次跑通与演示打磨
**Goal**: 把首次连接、首次发声和演示路径整理成可重复执行的成果
**Depends on**: Phase 4
**Requirements**: [SET-01, SET-02]
**Success Criteria** (what must be TRUE):
1. 用户可以按照文档在 Mac 上完成首次连接并听到钢琴音色
2. 用户可以用同一套链路为后续切换音色留下空间
3. 项目已经具备“拿给别人演示”的最小完整度
**Plans**: 2 plans

Plans:
- [ ] 05-01: 编写 Mac 首次连接与 GarageBand 使用说明
- [ ] 05-02: 做一轮端到端演示检查和体验收尾

## Progress

**Execution Order:**
Phases execute in numeric order: 1 -> 2 -> 3 -> 4 -> 5

| Phase | Plans Complete | Status | Completed |
|-------|----------------|--------|-----------|
| 1. 输入基础收束 | 0/2 | Not started | - |
| 2. 五音区单音交互 | 0/3 | Not started | - |
| 3. Mac MIDI 桥接 | 0/3 | Not started | - |
| 4. 可视化与调参 | 0/2 | Not started | - |
| 5. 首次跑通与演示打磨 | 0/2 | Not started | - |
