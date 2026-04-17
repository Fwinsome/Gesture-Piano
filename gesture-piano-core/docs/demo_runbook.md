# Gesture Piano 演示手册

## 目标

在给别人演示这个项目之前，按这份清单快速检查一遍。

## 演示前准备

1. 硬件已经连接并上电
2. 桥接程序启动命令已经准备好
3. 状态窗口可见
4. GarageBand 已经打开，并准备好“软件乐器”轨道

## 演示前要跑的命令

```powershell
python D:\Gesture\gesture-piano-core\tools\validation\phase3_validation_test.py
python D:\Gesture\gesture-piano-core\tools\validation\phase4_validation_test.py
python D:\Gesture\gesture-piano-core\tools\validation\phase5_docs_test.py
python D:\Gesture\gesture-piano-core\tools\validation\phase5_demo_test.py
```

## 演示启动顺序

1. 先启动桥接程序：

```powershell
python D:\Gesture\gesture-piano-core\tools\mac_bridge\bridge_main.py
```

2. 确认界面显示已连接状态。

3. 打开 GarageBand，并选择 `Gesture Piano` 这个虚拟 MIDI 输入。

4. 在观众看到系统之前，先自己确认至少有一次悬停能稳定发声。

## 演示过程中

- 尽量让状态窗口保持可见，方便确认实时状态。
- 优先演示那五个稳定音区，不要刻意去碰边界情况。
- 如果出了问题，优先从桥接程序开始重启。

## 如果现场出问题

- 没有连接：
  - 重新连接硬件
  - 重启桥接程序
- 没有声音：
  - 确认 GarageBand 当前是乐器轨道
  - 确认输入选的是 `Gesture Piano`
  - 确认界面里能看到激活音区变化
- 音符卡住：
  - 停掉桥接程序
  - 再次启动桥接程序，让清理逻辑重新跑一遍

## 演示成功判定

满足下面几项，就说明演示状态已经准备好：

- 连接状态稳定
- GarageBand 已经准备好接收输入
- 至少能稳定完成一次从左到右的音区悬停发声
