# Testing Patterns

**Analysis Date:** 2026-04-15

## Test Framework

**Runner:**
- Python standard library `unittest`
- No project-wide config file detected

**Assertion Library:**
- Built-in `unittest` assertions such as `assertEqual`, `assertTrue`, and `assertFalse`

**Run Commands:**
```bash
python "D:\Gesture\bbGesture-main-upload\Arduino\gesture_piano_usb\logic_reference_test.py"
python -m unittest "bbGesture-main-upload.Arduino.gesture_piano_usb.logic_reference_test"
```

## Test File Organization

**Location:**
- Tests are colocated with the logic they validate
- The only current automated test file is `bbGesture-main-upload/Arduino/gesture_piano_usb/logic_reference_test.py`

**Naming:**
- Modules use `*_test.py`
- The corresponding implementation stays adjacent, e.g. `logic_reference.py`

**Structure:**
```text
bbGesture-main-upload/
└── Arduino/
    └── gesture_piano_usb/
        ├── gesture_piano_usb.ino
        ├── logic_reference.py
        ├── logic_reference_test.py
        └── README.md
```

## Test Structure

**Suite Organization:**
- Test classes inherit from `unittest.TestCase`
- `setUp()` builds a reusable `GesturePianoConfig`
- Tests focus on pure function behavior and state-machine transitions

**Patterns:**
- Small deterministic unit tests
- No fixtures on disk
- No mocking framework used
- Arrange/act/assert is implicit rather than commented

## Mocking

**Framework:**
- None detected

**What gets tested instead:**
- Pure calculations such as `smooth_x()` and `zone_from_x()`
- Finite-state transitions in `update_state()`

**What is not tested:**
- Serial I/O
- ESP32 runtime behavior
- Arduino library integration
- Windows input side effects
- HTTP calls in the handwriting demo

## Coverage

**Current state:**
- Only the gesture piano reference logic has automated coverage
- I ran `python "bbGesture-main-upload\\Arduino\\gesture_piano_usb\\logic_reference_test.py"` in this workspace and all 8 tests passed

**Coverage gap summary:**
- No automated tests for `PC_Tools/`
- No hardware-in-the-loop or simulation tests for sketches
- No regression tests for serial message format contracts

## Test Types

**Unit Tests:**
- Pure Python logic only
- Fast and side-effect free

**Integration Tests:**
- None detected

**E2E / Hardware Tests:**
- Manual flashing, serial monitoring, and physical interaction are the de facto test strategy
- Calibration is verified by watching live serial output, documented in `Arduino/gesture_piano_usb/README.md`

## Recommended Pattern for Future Tests

- Keep state-heavy interaction logic mirrored in pure Python or another host-runnable layer
- Add regression tests whenever serial formats or threshold behavior changes
- Treat desktop demos as candidates for parser-level tests even if full OS side effects remain manual

---
*Testing analysis: 2026-04-15*
*Update when additional automated tests or hardware validation tooling are added*
