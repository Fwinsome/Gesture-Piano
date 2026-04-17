# Gesture Piano 首次用 GarageBand 跑通指南

## 目标

按下面的顺序操作，完成 Gesture Piano 第一次在 GarageBand 中发声。

## 开始前准备

- 手势传感器硬件已经连接好。
- 项目文件已经在本地可用。
- 你的 Mac 上已经安装 GarageBand。

## 启动前检查

第一次启动前，先运行下面两个检查：

```powershell
python D:\Gesture\gesture-piano-core\tools\validation\phase3_validation_test.py
python D:\Gesture\gesture-piano-core\tools\validation\phase4_validation_test.py
```

这两个命令都应该无失败地通过。

## 首次跑通步骤

1. 启动 Mac 侧桥接程序：

```powershell
python D:\Gesture\gesture-piano-core\tools\mac_bridge\bridge_main.py
```

2. 如果你当前的使用方式需要单独打开本地状态窗口，现在把它打开。

3. 确认状态窗口里能看到：
   - 已连接状态
   - 手指悬停到传感器上方时，当前激活音区会实时变化

4. 打开 GarageBand。

5. 新建或打开一个“软件乐器”轨道。

6. 在 GarageBand 中，选择桥接程序暴露出来的虚拟 MIDI 输入：
   - `Gesture Piano`

7. 选择一个钢琴音色。

8. 在传感器的几个手势音区上方悬停，确认 GarageBand 能发出声音。

## 如果没有成功发声

- 如果桥接程序提示没有找到兼容设备：
  - 重新连接传感器
  - 重启桥接程序
- 如果状态窗口没有显示已连接：
  - 确认硬件已经上电
  - 确认桥接程序正在运行
- 如果 GarageBand 没有声音：
  - 确认当前轨道是“软件乐器”轨道
  - 确认 MIDI 输入选的是 `Gesture Piano`
  - 确认状态窗口里能看到激活音区变化

## 成功判定

满足下面几项，就说明首次跑通成功了：

- 桥接程序正在运行
- 状态窗口显示已连接
- 你在五个音区上方悬停时，GarageBand 能收到对应的音符变化
