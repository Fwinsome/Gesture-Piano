# Gesture Piano Core Serial Protocol (Phase 1)

This document defines the stable machine-readable serial line emitted by `gesture_piano_core.ino`.

## Machine Line Format

One line per sample window:

```text
DATA x=<int> y=<int> z=<int> active=<0|1> zone=<int> fx=<float>
```

## Field Definitions

- `x`: raw X value from sensor. `-1` when no position is detected.
- `y`: raw Y value from sensor. `-1` when no position is detected.
- `z`: raw Z value from sensor. `-1` when no position is detected.
- `active`: current trigger state (`1` means tone is active, `0` means idle).
- `zone`: active zone index. `-1` when idle.
- `fx`: filtered X value used for zone decision and anti-jitter handling.

## Ordering Rule

Field order is fixed and must remain:

1. `x`
2. `y`
3. `z`
4. `active`
5. `zone`
6. `fx`

Do not reorder existing keys. New keys, if needed later, must be appended to the end for backward compatibility.

## Sample Lines

```text
DATA x=32450 y=30812 z=46200 active=1 zone=2 fx=32194.4
DATA x=-1 y=-1 z=-1 active=0 zone=-1 fx=32194.4
```
