# Gesture Piano Core

This directory is the canonical source root for the non-contact toy piano project.

## Scope

- Active firmware development for the gesture piano
- Reference logic and local regression tests
- Protocol notes used by future Mac bridge work

## Canonical Rule

Only edit source code in `gesture-piano-core/` for new development.

The following directories remain reference-only snapshots:

- `bbGesture-main-upload/`
- `temp_upload_workspace/`
- `手势传感器/`

## Current Layout

```text
gesture-piano-core/
├── Arduino/gesture_piano_core/gesture_piano_core.ino
├── Arduino/gesture_piano_core/protocol_notes.md
└── tools/logic_reference/
    ├── logic_reference.py
    └── logic_reference_test.py
```

## Protocol Contract

Machine-readable serial schema is documented in:

- `gesture-piano-core/Arduino/gesture_piano_core/protocol_notes.md`

## Local Test

```powershell
python D:\Gesture\gesture-piano-core\tools\logic_reference\logic_reference_test.py
```

## Phase Alignment

This repository layout follows Phase 1 decisions in:

- `.planning/phases/01-input-foundation/01-CONTEXT.md`
- `.planning/phases/01-input-foundation/01-RESEARCH.md`
