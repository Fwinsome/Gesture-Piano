# Codebase Structure

**Analysis Date:** 2026-04-15

## Canonical Update (Phase 1)

- Active development root is now `gesture-piano-core/`.
- `bbGesture-main-upload/`, `temp_upload_workspace/`, and `手势传感器/` are reference-only snapshots.
- New firmware and protocol work should be added under:
  - `gesture-piano-core/Arduino/gesture_piano_core/`
  - `gesture-piano-core/tools/logic_reference/`

## Directory Layout

```text
Gesture/
├── bbGesture-main-upload/                 # Primary readable source copy used for mapping
│   ├── Arduino/                           # Firmware sketches and reference logic
│   ├── IMG/                               # Product image assets
│   ├── Libs/                              # Bundled Arduino library zip
│   ├── PCB/                               # Gerber, BOM, schematic artifacts
│   ├── PC_Tools/                          # Desktop Python demos
│   ├── README.md                          # Chinese overview (encoding currently garbled in terminal)
│   └── README_EN.md                       # English overview
├── temp_upload_workspace/
│   └── bbGesture-main-clean/              # Clean duplicate copy plus `README_copy_test.md`
├── 手势传感器/
│   ├── bbGesture-main/                    # Another bundled project copy
│   └── MGC3130 - Hardware Reference Package V1.0.5/  # Vendor hardware reference material
├── _tmp_ibom_extract/                     # Temporary extraction workspace
├── circuit.png                            # Standalone image asset
└── 图文教程（1-4）*.html                   # Saved tutorial pages
```

## Directory Purposes

**`bbGesture-main-upload/`:**
- Purpose: current best candidate for the canonical source tree
- Contains: 4 Arduino sketches, 5 Python files, 3 Markdown docs, PCB/library assets
- Key files: `README_EN.md`, `Arduino/gesture_piano_usb/gesture_piano_usb.ino`, `PC_Tools/gameControl.py`
- Subdirectories:
  - `Arduino/gesture/` basic gesture demo
  - `Arduino/position/` raw XYZ output demo
  - `Arduino/gesture_piano_usb/` ESP32 piano feature plus local tests
  - `Arduino/gesture_with_ws2812/` LED/GIF demo

**`temp_upload_workspace/bbGesture-main-clean/`:**
- Purpose: upload/prep duplicate of the same source tree
- Contains: same layout and sampled file hashes as `bbGesture-main-upload/`
- Key files: `README_copy_test.md` indicates this copy is being used for file-transfer validation

**`手势传感器/`:**
- Purpose: Chinese-named packaging folder containing another source copy plus vendor reference hardware bundle
- Contains: `bbGesture-main/` and `MGC3130 - Hardware Reference Package V1.0.5/`
- Key files: `Gerber_bbGesture-改97.zip`, vendor PDFs and production data

## Key File Locations

**Entry Points:**
- `bbGesture-main-upload/Arduino/gesture/gesture.ino` - simplest firmware starting point
- `bbGesture-main-upload/Arduino/position/position.ino` - raw position streaming
- `bbGesture-main-upload/Arduino/gesture_piano_usb/gesture_piano_usb.ino` - richest verified firmware behavior
- `bbGesture-main-upload/PC_Tools/gameControl.py` - host keyboard/mouse control

**Configuration:**
- No dedicated config files exist
- Hard-coded ports and thresholds live inside the source files themselves

**Core Logic:**
- `bbGesture-main-upload/Arduino/gesture_piano_usb/logic_reference.py` - pure Python mirror of the piano state machine
- `bbGesture-main-upload/Arduino/gesture_with_ws2812/gesture_with_ws2812.ino` - concurrent task-based display logic

**Testing:**
- `bbGesture-main-upload/Arduino/gesture_piano_usb/logic_reference_test.py` - only detected automated test file

**Documentation:**
- `bbGesture-main-upload/README_EN.md` - cleanest overview document
- `bbGesture-main-upload/Arduino/gesture_piano_usb/README.md` - hardware wiring, upload, and calibration guide

## Naming Conventions

**Files:**
- Arduino sketches use feature-directory plus same-name sketch file, e.g. `gesture/gesture.ino`
- Python helpers use snake_case files, e.g. `logic_reference.py`
- Tests use `_test.py` suffix rather than `test_*.py`

**Directories:**
- Feature-based directories under `Arduino/`
- Asset folders are noun-based: `IMG/`, `Libs/`, `PCB/`, `PC_Tools/`

**Special Patterns:**
- Duplicate project trees exist in parallel instead of branching history
- `.git/` directories are present but incomplete, so versioned/non-versioned boundaries are unclear

## Where to Add New Code

**New firmware behavior:**
- Primary code: `bbGesture-main-upload/Arduino/<feature>/`
- Logic validation: colocate a Python reference module if behavior is stateful or calibration-heavy
- User instructions: add or update a feature README near the sketch

**New desktop demo:**
- Implementation: `bbGesture-main-upload/PC_Tools/`
- Any parsing contract should align with the serial format emitted by the target sketch

**New hardware or manufacturing assets:**
- Project-specific outputs: `bbGesture-main-upload/PCB/`
- Vendor reference material: `手势传感器/MGC3130 - Hardware Reference Package V1.0.5/`

## Special Directories

**`.planning/codebase/`:**
- Purpose: generated codebase map for GSD workflows
- Source: manual mapping performed in this session
- Committed: intended to be tracked by future GSD workflow commits

**`_tmp_ibom_extract/`:**
- Purpose: temporary extraction area
- Source: likely generated from hardware BOM / interactive BOM tooling
- Committed: should be treated as scratch unless proven otherwise

---
*Structure analysis: 2026-04-15*
*Update when directory ownership or canonical source path changes*
