# Technology Stack

**Analysis Date:** 2026-04-15

## Languages

**Primary:**
- C++ for Arduino sketches in `bbGesture-main-upload/Arduino/**/*.ino`
- Python 3 for PC-side demos and local logic verification in `bbGesture-main-upload/PC_Tools/*.py` and `bbGesture-main-upload/Arduino/gesture_piano_usb/*.py`

**Secondary:**
- Markdown for end-user and build notes in `bbGesture-main-upload/README_EN.md` and `bbGesture-main-upload/Arduino/gesture_piano_usb/README.md`
- Binary hardware assets in `bbGesture-main-upload/PCB/`, `bbGesture-main-upload/Libs/`, and `手势传感器/MGC3130 - Hardware Reference Package V1.0.5/`

## Runtime

**Environment:**
- Arduino-compatible MCU runtime for `gesture.ino` and `position.ino`
- ESP32 Arduino runtime for `gesture_piano_usb.ino` and `gesture_with_ws2812.ino`
- Desktop Python runtime on Windows for serial-driven demos in `PC_Tools/`

**Package Manager:**
- No manifest file such as `package.json`, `requirements.txt`, or `pyproject.toml`
- Dependencies are installed manually through Arduino IDE and system Python

## Frameworks

**Core:**
- `DFRobot_MGC3130` Arduino library loaded by every sensor sketch
- `Wire` for I2C communication in `Arduino/gesture_piano_usb/gesture_piano_usb.ino`
- ESP32 LEDC APIs for tone generation in `Arduino/gesture_piano_usb/gesture_piano_usb.ino`
- FreeRTOS task primitives, `LittleFS`, `AnimatedGIF`, and `Adafruit_NeoPixel` in `Arduino/gesture_with_ws2812/gesture_with_ws2812.ino`

**Desktop / Demo:**
- `pyserial` for serial ingestion in `PC_Tools/gameControl.py`, `PC_Tools/gameGesture.py`, and `PC_Tools/handWriting.py`
- `pynput`, `keyboard`, and `pywin32` for host input simulation on Windows
- `matplotlib` and `tkinter` for live trace rendering in `PC_Tools/handWriting.py`
- `requests` for Google handwriting API calls in `PC_Tools/handWriting.py`

**Testing:**
- Python standard library `unittest` in `Arduino/gesture_piano_usb/logic_reference_test.py`

## Key Dependencies

**Critical:**
- `DFRobot_MGC3130` - sensor communication and gesture/position decoding
- `pyserial` - desktop side bridge from MCU serial output to host automation
- `pynput` / `keyboard` / `win32api` - turn recognized gestures into mouse and keyboard events
- `AnimatedGIF` and `Adafruit_NeoPixel` - gesture-to-animation feedback path on the ESP32 LED matrix sketch

**Infrastructure:**
- `LittleFS` - local GIF asset storage on ESP32
- Google Input Tools handwriting endpoint - remote recognition backend used by `PC_Tools/handWriting.py`

## Configuration

**Environment:**
- Serial ports are hard-coded, for example `COM3` and `COM15` in `PC_Tools/gameGesture.py` and `PC_Tools/gameControl.py`
- Sensor thresholds and calibration constants are hard-coded in sketches, especially `X_MIN`, `X_MAX`, `Z_ON`, and `Z_OFF` in `Arduino/gesture_piano_usb/gesture_piano_usb.ino`
- No `.env`, config module, or centralized settings layer exists

**Build:**
- Arduino IDE / ESP32 board package setup is described only in `Arduino/gesture_piano_usb/README.md`
- Required Arduino libraries are bundled as archives under `Libs/` rather than declared in a machine-readable file

## Platform Requirements

**Development:**
- Windows is the practical primary platform because desktop tools assume COM ports and Win32 input APIs
- Arduino IDE plus ESP32 board support are required for firmware work

**Production / Deployment:**
- Firmware is flashed directly to sensor-attached boards; there is no packaged release pipeline
- Hardware artifacts are distributed as zip/pdf files in `PCB/` and `手势传感器/MGC3130 - Hardware Reference Package V1.0.5/`

## Workspace Notes

- `bbGesture-main-upload/` is the most complete and easiest-to-read source tree in the workspace
- `temp_upload_workspace/bbGesture-main-clean/` is byte-identical to the main source for sampled code files, plus an extra `README_copy_test.md`
- `手势传感器/bbGesture-main/` appears to be another copy packaged alongside reference hardware files
- Visible `.git/` directories are incomplete and do not behave as valid git repositories

---
*Stack analysis: 2026-04-15*
*Update after dependency or hardware workflow changes*
