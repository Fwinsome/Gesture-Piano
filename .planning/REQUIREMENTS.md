# Requirements: 非接触式少按键玩具钢琴

**Defined:** 2026-04-15
**Core Value:** 用户只靠手指在传感器上方悬停，就能稳定、直观地触发对应音符，并在 Mac 上听到清晰可用的钢琴声。

## v1 Requirements

### Play Interaction

- [ ] **PLAY-01**: 用户可以在传感器上方的 5 个固定空间区域中悬停手指，并让每个区域对应一个独立音符
- [ ] **PLAY-02**: 用户在 v1 中任一时刻只会听到一个激活音符，不会因为多区抖动同时触发多个音
- [ ] **PLAY-03**: 用户把手指移动到有效悬停距离内时，系统会在可感知延迟内触发对应音符
- [ ] **PLAY-04**: 用户把手指移出有效悬停距离、离开可跟踪区域或设备失去跟踪时，当前音符会停止
- [ ] **PLAY-05**: 用户在某个音区内稳定悬停时，系统不会在相邻音区之间来回抖动切换

### MIDI Output

- [ ] **MIDI-01**: 用户可以在 Mac 上把该设备/桥接程序作为可用 MIDI 输入链路接入宿主软件
- [ ] **MIDI-02**: 宿主软件会收到与 5 个音区一一对应的标准 MIDI `note_on` 和 `note_off` 事件
- [ ] **MIDI-03**: 用户在拔掉设备、关闭桥接程序或连接异常中断时，不会遇到持续卡住不停止的音符

### Visualization

- [ ] **VIS-01**: 用户可以在电脑界面上看到当前连接状态（未连接、已连接、正在接收数据）
- [ ] **VIS-02**: 用户可以在电脑界面上实时看到当前激活的是哪一个音区

### Calibration

- [ ] **CAL-01**: 用户可以在不修改源码的情况下调整影响触发稳定性的核心参数（至少包含音区范围和悬停阈值）
- [ ] **CAL-02**: 用户在调整参数后，可以立刻通过界面和实际发声反馈判断设置是否变好

### Setup

- [ ] **SET-01**: 用户可以按照项目文档在 Mac 上完成从硬件连接到 MIDI 发声的首次跑通
- [ ] **SET-02**: 用户可以在 Mac 宿主中先听到钢琴音色，并为后续切换成其他音色保留空间

## v2 Requirements

### Instrument Expansion

- **INST-01**: 用户可以切换不同乐器音色而不仅限于钢琴
- **INST-02**: 用户可以保存和加载不同表面 / 摆放方式的校准配置

### Play Expansion

- **PLAY-06**: 用户可以使用 7 个或更多音区
- **PLAY-07**: 用户可以进行双手或多指演奏

## Out of Scope

| Feature | Reason |
|---------|--------|
| iPhone / Android 优先接入 | 第一版先专注 Mac，减少变量 |
| 板载高保真钢琴合成 | 先用 MIDI 打通核心交互 |
| 多指和弦 | 第一版先保证单音稳定，不先扩展复杂识别 |
| 对所有平面材质都做稳定承诺 | 不同材质和厚度差异大，第一版只验证有限场景 |
| 完整钢琴键盘模拟 | 项目定位是简化版玩具钢琴 |

## Traceability

| Requirement | Phase | Status |
|-------------|-------|--------|
| PLAY-01 | Phase 2 | Pending |
| PLAY-02 | Phase 2 | Pending |
| PLAY-03 | Phase 2 | Pending |
| PLAY-04 | Phase 2 | Pending |
| PLAY-05 | Phase 2 | Pending |
| MIDI-01 | Phase 3 | Pending |
| MIDI-02 | Phase 3 | Pending |
| MIDI-03 | Phase 3 | Pending |
| VIS-01 | Phase 4 | Pending |
| VIS-02 | Phase 4 | Pending |
| CAL-01 | Phase 4 | Pending |
| CAL-02 | Phase 4 | Pending |
| SET-01 | Phase 5 | Pending |
| SET-02 | Phase 5 | Pending |

**Coverage:**
- v1 requirements: 14 total
- Mapped to phases: 14
- Unmapped: 0

---
*Requirements defined: 2026-04-15*
*Last updated: 2026-04-15 after initial definition*
