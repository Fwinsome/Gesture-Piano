# External Integrations

**Analysis Date:** 2026-04-15

## APIs & External Services

**Sensor / Embedded Integration:**
- Microchip MGC3130 gesture sensor accessed through the `DFRobot_MGC3130` wrapper
  - Integration method: I2C plus control/status pins in `Arduino/gesture/*.ino`, `Arduino/position/position.ino`, and ESP32 sketches
  - Auth: none
  - External dependency: physical sensor board and matching electrode board

**Remote API:**
- Google Input Tools handwriting endpoint used by `bbGesture-main-upload/PC_Tools/handWriting.py`
  - Integration method: HTTPS POST via `requests`
  - Auth: none in code
  - Endpoint: `https://www.google.com/inputtools/request?ime=handwriting&app=mobilesearch&cs=1&oe=UTF-8`

## Data Storage

**Local Device Storage:**
- ESP32 `LittleFS` in `Arduino/gesture_with_ws2812/gesture_with_ws2812.ino`
  - Purpose: stores GIF animation files such as `/Right.gif`, `/Left.gif`, and `/question.gif`
  - Access pattern: mounted at runtime and loaded into a RAM buffer before playback

**Binary Assets in Workspace:**
- `bbGesture-main-upload/PCB/*.zip` and `bbGesture-main-upload/PCB/SCH_bbGesture.pdf`
  - Purpose: board manufacturing and schematic assets
- `bbGesture-main-upload/Libs/DFRobot_MGC3130.zip`
  - Purpose: manually imported Arduino dependency archive

**Caching / Database:**
- None detected

## Authentication & Identity

**Auth Provider:**
- None detected
- Desktop tools are local utilities and do not implement user accounts or session state

## Monitoring & Observability

**Logs / Telemetry:**
- Serial console output is the only observability path for firmware sketches
- Python demo scripts print raw serial messages and recognized actions to stdout
- No error tracker, analytics service, or structured log sink is present

## CI/CD & Deployment

**Hosting:**
- None
- Firmware deployment is manual via Arduino IDE / ESP32 upload tooling

**CI Pipeline:**
- None detected
- No GitHub Actions, no test automation config, and no release scripts were found

## Environment Configuration

**Development:**
- Required local values are edited directly in source files
- Examples:
  - `serial_port = "COM3"` in `bbGesture-main-upload/PC_Tools/gameGesture.py`
  - `keyboard_monitor = SerialMonitor('COM15', 'keyboard')` in `bbGesture-main-upload/PC_Tools/gameControl.py`
  - calibration constants in `bbGesture-main-upload/Arduino/gesture_piano_usb/gesture_piano_usb.ino`

**Production / Device:**
- Firmware behavior depends on wiring and on-device asset availability rather than environment variables
- Hardware setup instructions live in `bbGesture-main-upload/Arduino/gesture_piano_usb/README.md`

## Webhooks & Callbacks

**Incoming:**
- None

**Outgoing:**
- Google handwriting request from `PC_Tools/handWriting.py` is the only outbound network callback style integration
- Desktop control scripts also emit OS-level mouse and keyboard events as a side effect of recognized gestures

## OS / Hardware Touchpoints

**Windows Input APIs:**
- `pynput` and `win32api.mouse_event` drive keyboard and mouse control in `PC_Tools/gameGesture.py` and `PC_Tools/gameControl.py`
  - Risk: behavior is Windows-specific and assumes foreground desktop control is acceptable

**Serial Connectivity:**
- All desktop demos depend on USB serial connections to flashed boards
  - Ports are static in code and must be changed manually per machine

---
*Integration audit: 2026-04-15*
*Update when adding or removing external services, APIs, or hardware dependencies*
