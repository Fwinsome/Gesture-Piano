---
phase: 01-input-foundation
plan: 02
subsystem: "firmware-input-protocol"
tags: ["serial-contract", "stability", "phase-1"]
provides: ["stable DATA line schema", "5-zone conservative state machine", "updated regression tests"]
affects: ["phase-3-mac-bridge", "phase-4-visualization"]
tech-stack:
  added: []
  patterns: ["fixed-order machine protocol", "hold-sample zone switching"]
key-files:
  created:
    - gesture-piano-core/Arduino/gesture_piano_core/protocol_notes.md
  modified:
    - gesture-piano-core/Arduino/gesture_piano_core/gesture_piano_core.ino
    - gesture-piano-core/tools/logic_reference/logic_reference.py
    - gesture-piano-core/tools/logic_reference/logic_reference_test.py
    - gesture-piano-core/README.md
key-decisions:
  - "Set ZONE_COUNT to 5 for MVP toy-piano scope"
  - "Require 3 stable samples before zone switch while active"
  - "Emit deterministic DATA line with x/y/z/active/zone/fx fields"
patterns-established:
  - "Protocol and reference logic evolve together with matching tests"
duration: "18min"
completed: 2026-04-15
---

# Phase 1: serial protocol and stability hardening Summary

**Phase 1 input layer now outputs a stable machine-readable contract and uses conservative anti-jitter switching for 5-zone single-note behavior.**

## Performance

- **Duration:** 18min
- **Tasks:** 3
- **Files modified:** 5

## Accomplishments

- Updated firmware to 5 zones and added zone-switch hold logic (`ZONE_SWITCH_HOLD_SAMPLES=3`) to reduce boundary flapping.
- Replaced ad-hoc raw output with fixed-order machine line: `DATA x= y= z= active= zone= fx=`.
- Added `protocol_notes.md` and aligned Python reference logic/tests with new behavior.
- Ran regression tests successfully (`Ran 9 tests ... OK`).

## Task Commits

1. **Task 1: Define and implement stable serial protocol line** - `n/a (git metadata incomplete)`
2. **Task 2: Apply conservative stability tuning for 5-zone single-note input** - `n/a (git metadata incomplete)`
3. **Task 3: Synchronize reference logic and regression tests** - `n/a (git metadata incomplete)`

## Files Created/Modified

- `gesture-piano-core/Arduino/gesture_piano_core/gesture_piano_core.ino` - protocol format + conservative zone-switch logic.
- `gesture-piano-core/Arduino/gesture_piano_core/protocol_notes.md` - locked machine protocol field definitions.
- `gesture-piano-core/tools/logic_reference/logic_reference.py` - mirrored zone-hold behavior.
- `gesture-piano-core/tools/logic_reference/logic_reference_test.py` - updated 5-zone and hold-sample assertions.
- `gesture-piano-core/README.md` - protocol doc path added.

## Decisions & Deviations

No behavioral deviation from plan intent.  
Operational note: commit hashes are unavailable because local git metadata remains incomplete.

## Next Phase Readiness

Input contract is now deterministic and documented, so Phase 3 Mac bridge can parse stable fields without depending on human-readable debug text.
