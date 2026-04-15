# Coding Conventions

**Analysis Date:** 2026-04-15

## Naming Patterns

**Files:**
- Arduino sketches use one directory per demo with a same-name `.ino` file, for example `gesture/gesture.ino`
- Python utility files use snake_case names, for example `logic_reference.py`
- Tests use `_test.py` naming and stay adjacent to the module they verify

**Functions:**
- Firmware functions generally use Arduino-style camelCase, such as `startToneForZone`, `readSensorSample`, and `maybePrintRaw`
- Python desktop code mixes snake_case (`handle_serial_data`) with method names on classes (`process_keyboard`, `calculate_mouse_speed`)

**Variables:**
- Constants in the richer sketches are UPPER_SNAKE_CASE, especially in `gesture_piano_usb.ino`
- Hardware pin variables in simpler sketches use short mixed-case names like `DPin` and `MCLRPin`
- Runtime state is usually held in mutable globals or simple structs/classes

**Types:**
- C++ uses `struct` for small state containers, e.g. `SensorSample` and `PianoState`
- Python reference code uses `@dataclass(frozen=True)` for immutable state snapshots

## Code Style

**Formatting:**
- No formatter or linter configuration files were found
- Indentation is 2 spaces in older Arduino examples and 4 spaces in newer Python code
- Semicolons are standard in Arduino/C++, absent in Python
- The newer ESP32 piano sketch is noticeably cleaner and more modular than the older one-file demos

**Linting:**
- None detected
- Style consistency is enforced only by local editing habits

## Import / Include Organization

**Arduino Order:**
1. Core framework headers such as `Wire.h`
2. Sensor and peripheral libraries
3. Local constants, structs, and helper functions

**Python Order:**
1. Standard library imports such as `threading`, `time`, and `dataclasses`
2. Third-party libraries such as `serial`, `requests`, `matplotlib`, and `pynput`
3. Local imports for tests, as seen in `logic_reference_test.py`

## Error Handling

**Patterns:**
- Firmware retries sensor initialization in a blocking loop until the hardware responds
- Python scripts catch broad `Exception` inside long-running loops and print diagnostics
- Most functions return early on invalid sensor state rather than nesting deeply

**Guidance for new code:**
- Prefer the newer `gesture_piano_usb` pattern: small helpers, explicit state structs, and guard clauses
- Avoid adding more one-off global behavior without a named helper or state transition function

## Logging

**Framework:**
- `Serial.println` / `Serial.print` on firmware
- `print()` on Python scripts

**Patterns:**
- Logs are human-readable and double as machine-readable integration messages
- Message wording matters because desktop scripts compare full strings such as `"Flick Down to Up"`

## Comments

**When comments appear:**
- Older example sketches rely on block comments from the original library examples
- Newer code uses sparse comments to explain calibration intent, hysteresis windows, and hardware wiring steps

**Guidance:**
- Follow the newer style: explain thresholds, protocol assumptions, and hardware caveats
- Avoid restating obvious assignment statements

## Function and Module Design

**Observed direction:**
- Legacy demos are flat and sketch-centric
- The best current pattern is visible in `gesture_piano_usb.ino` plus `logic_reference.py`:
  - extract pure calculations into helper functions
  - keep state transitions explicit
  - provide a host-side reference implementation for tricky logic

**Exports / public API:**
- There are no package-level module boundaries
- Public surface is effectively each sketch file and each standalone Python script

---
*Convention analysis: 2026-04-15*
*Update when shared style tooling or stronger module boundaries are introduced*
