# Architecture

**Analysis Date:** 2026-04-15

## Pattern Overview

**Overall:** Embedded demo workspace with a firmware-first monolith plus optional desktop companion scripts

**Key Characteristics:**
- The core product behavior originates on-device in Arduino / ESP32 sketches
- Desktop Python utilities subscribe to serial output and convert it into host automation or visualization
- Hardware design assets and firmware sources live side-by-side in the same workspace
- The workspace contains multiple near-duplicate source trees rather than one clean canonical repository

## Layers

**Hardware / Sensor Layer:**
- Purpose: expose hand position and gesture events from the MGC3130 hardware
- Contains: `Arduino/gesture/gesture.ino`, `Arduino/position/position.ino`, `Libs/DFRobot_MGC3130.zip`
- Depends on: physical sensor board, I2C wiring, Arduino runtime
- Used by: all higher-level firmware and PC demos

**Firmware Behavior Layer:**
- Purpose: map raw sensor signals into a concrete interactive behavior
- Contains:
  - simple gesture printing in `Arduino/gesture/gesture.ino`
  - zone-to-tone state machine in `Arduino/gesture_piano_usb/gesture_piano_usb.ino`
  - gesture-triggered LED/GIF playback in `Arduino/gesture_with_ws2812/gesture_with_ws2812.ino`
- Depends on: sensor layer and board-specific peripherals
- Used by: end users and desktop tooling over serial

**Reference Logic / Verification Layer:**
- Purpose: mirror the piano state machine in pure Python so logic can be checked off-device
- Contains: `Arduino/gesture_piano_usb/logic_reference.py` and `logic_reference_test.py`
- Depends on: Python standard library only
- Used by: developers verifying zone mapping and hysteresis logic

**Desktop Interaction Layer:**
- Purpose: consume serial messages and drive host-side experiences
- Contains:
  - gesture-to-click in `PC_Tools/gameGesture.py`
  - continuous keyboard/mouse control in `PC_Tools/gameControl.py`
  - handwriting capture and recognition in `PC_Tools/handWriting.py`
- Depends on: serial output format emitted by firmware, Windows APIs, optional internet access for handwriting
- Used by: demonstration scenarios on a connected PC

## Data Flow

**Firmware Gesture Demo Flow:**
1. MCU boots and initializes `DFRobot_MGC3130`
2. `sensorDataRecv()` refreshes the latest packet from the sensor
3. Sketch queries high-level state such as `getGestureInfo()` or `havePositionInfo()`
4. Sketch emits behavior:
   - serial debug text
   - audio tone changes
   - WS2812 matrix animation changes
5. Optional desktop consumer reacts to the serial stream

**Desktop Control Flow:**
1. A flashed board writes structured lines or gesture labels to serial
2. Python script opens a fixed COM port
3. Script parses incoming text into coordinates or gesture tokens
4. Script maps that input to host-side actions such as key presses, mouse movement, or HTTP recognition
5. Result is reflected either on the host OS or back into the user interface window

**State Management:**
- Most sketches are single-process loop-based programs with in-memory mutable globals
- The LED/GIF sketch is the exception and uses two FreeRTOS tasks plus a mutex to coordinate sensor and rendering work

## Key Abstractions

**Gesture Sensor Wrapper:**
- Purpose: hide raw protocol details behind high-level methods
- Examples: `myGesture.begin()`, `sensorDataRecv()`, `getGestureInfo()`, `havePositionInfo()`
- Pattern: library wrapper object instantiated once per sketch

**State Machine:**
- Purpose: convert continuous sensor position into discrete interaction states
- Examples: `PianoState` in `gesture_piano_usb.ino` and `GesturePianoState` in `logic_reference.py`
- Pattern: explicit thresholds plus hysteresis window

**Serial Bridge:**
- Purpose: connect firmware output to desktop automation
- Examples: `SerialMonitor` in `PC_Tools/gameControl.py`, `handle_serial_data()` in `PC_Tools/gameGesture.py`
- Pattern: background reader thread plus imperative side effects

## Entry Points

**Firmware Entry Points:**
- `bbGesture-main-upload/Arduino/gesture/gesture.ino` - basic gesture recognition example
- `bbGesture-main-upload/Arduino/position/position.ino` - raw XYZ streaming example
- `bbGesture-main-upload/Arduino/gesture_piano_usb/gesture_piano_usb.ino` - ESP32 USB-powered piano sketch
- `bbGesture-main-upload/Arduino/gesture_with_ws2812/gesture_with_ws2812.ino` - ESP32 LED matrix sketch

**Desktop Entry Points:**
- `bbGesture-main-upload/PC_Tools/gameGesture.py`
- `bbGesture-main-upload/PC_Tools/gameControl.py`
- `bbGesture-main-upload/PC_Tools/handWriting.py`

## Error Handling

**Strategy:** Fail by printing to serial/stdout and retrying or continuing

**Patterns:**
- Sensor initialization loops until success in most sketches
- Desktop scripts catch broad exceptions inside serial loops and print errors
- There is no centralized recovery strategy, no retries for remote HTTP requests beyond a single call, and no persistent diagnostics

## Cross-Cutting Concerns

**Calibration:**
- Core interaction quality depends on per-device threshold tuning, but calibration values live directly in code

**Debugging:**
- Serial output is both a debug mechanism and a machine-readable integration boundary

**Duplication Management:**
- Workspace-level duplication is a practical architectural concern because `bbGesture-main-upload/`, `temp_upload_workspace/bbGesture-main-clean/`, and `手势传感器/bbGesture-main/` overlap heavily

---
*Architecture analysis: 2026-04-15*
*Update when core interaction patterns or source-tree ownership changes*
