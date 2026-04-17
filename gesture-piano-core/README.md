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

## Phase 2 Validation

Use this before changing single-note interaction behavior:

```powershell
python D:\Gesture\gesture-piano-core\tools\validation\phase2_validation_test.py
```

## Phase 3 Validation

Use this before changing the Mac MIDI bridge behavior:

```powershell
python D:\Gesture\gesture-piano-core\tools\validation\phase3_validation_test.py
```

## Phase 4 Validation

Use this before changing the local visualization and tuning window:

```powershell
python D:\Gesture\gesture-piano-core\tools\validation\phase4_validation_test.py
```

## First Run

Canonical GarageBand first-run path:

- `gesture-piano-core/docs/first_run_garageband.md`

## Demo Prep

Checklist before showing the project:

- `gesture-piano-core/docs/demo_runbook.md`

## Phase Alignment

This repository layout follows Phase 1 decisions in:

- `.planning/phases/01-input-foundation/01-CONTEXT.md`
- `.planning/phases/01-input-foundation/01-RESEARCH.md`
