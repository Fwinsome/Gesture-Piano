# Codebase Concerns

**Analysis Date:** 2026-04-15

## Tech Debt

**Workspace duplication:**
- Issue: the same project appears in `bbGesture-main-upload/`, `temp_upload_workspace/bbGesture-main-clean/`, and `手势传感器/bbGesture-main/`
- Why: likely packaging, upload preparation, and archival copies were all kept together
- Impact: edits can land in the wrong tree, and future planning may target a stale copy
- Fix approach: declare one canonical source root and archive or ignore the others

**Configuration in source code:**
- Issue: COM ports, calibration thresholds, and hardware pin mappings are embedded directly in scripts and sketches
- Why: simplest way to get demos working on one machine / one board
- Impact: portability is poor and regressions are easy during device swaps
- Fix approach: extract device profiles or config headers, and document defaults separately from source

**Broken repository metadata:**
- Issue: visible `.git/` directories only contain fragments such as `config.lock`, `description`, `hooks/`, and `info/`
- Why: likely copied from partial exports rather than real repositories
- Impact: git-based history, diffing, and GSD commits can fail or become misleading
- Fix approach: initialize a real repository for the canonical tree and remove orphaned git metadata from copies

## Known Bugs / Reliability Risks

**Terminal encoding mismatch for Chinese docs:**
- Symptoms: `README.md` renders as mojibake in this shell session
- Trigger: reading Chinese Markdown files with the current console encoding
- Workaround: use `README_EN.md` or open files in an editor with explicit UTF-8 handling
- Root cause: encoding mismatch between file content and shell display

**Serial contract fragility:**
- Symptoms: desktop automation silently breaks if firmware log strings change
- Trigger: editing labels like `"Flick Down to Up"` or coordinate formatting
- Workaround: keep string outputs stable or update every dependent script at the same time
- Root cause: scripts such as `PC_Tools/gameGesture.py` rely on exact string equality

## Security Considerations

**Remote text recognition call:**
- Risk: `PC_Tools/handWriting.py` sends captured stroke data to Google over the public internet
- Current mitigation: none beyond standard HTTPS
- Recommendations: make this opt-in, document privacy implications, and consider an offline recognizer for sensitive usage

**Host input injection:**
- Risk: desktop tools can press keys, click the mouse, or move the pointer unexpectedly
- Current mitigation: user must launch the script manually
- Recommendations: add an obvious enable/disable hotkey and safer startup defaults

## Performance Bottlenecks

**Busy-loop desktop demo:**
- Problem: `PC_Tools/gameGesture.py` keeps the main thread alive with `while True: pass`
- Measurement: no formal benchmark, but this pattern needlessly burns CPU
- Cause: thread lifecycle is kept alive by a spin loop
- Improvement path: replace with `time.sleep()` or a proper event/join model

**GIF playback memory pressure:**
- Problem: `gesture_with_ws2812.ino` allocates a fixed 32 KB GIF buffer on-device
- Measurement: static allocation only, no profiling found
- Cause: whole-file loading simplifies playback
- Improvement path: stream frames or enforce tighter asset-size constraints with checks

## Fragile Areas

**`gesture_with_ws2812.ino`:**
- Why fragile: combines filesystem I/O, animation decoding, mutexes, and dual-core tasks in one sketch
- Common failures: race conditions around GIF switching, mount/load failures, memory exhaustion
- Safe modification: change one subsystem at a time and test on real hardware after each edit
- Test coverage: none

**`PC_Tools/handWriting.py`:**
- Why fragile: UI rendering, serial parsing, timing logic, and remote HTTP recognition are tightly coupled
- Common failures: malformed serial lines, Tk redraw issues, network failures, unintended repeated recognition
- Safe modification: separate parsing and recognition code before adding new behavior
- Test coverage: none

## Dependencies at Risk

**Manual Python dependencies:**
- Risk: there is no `requirements.txt`, so reproducing the exact environment is guesswork
- Impact: onboarding and automation are brittle
- Migration plan: add a minimal dependency manifest and platform notes for Windows-only packages

**Bundled Arduino zip dependency:**
- Risk: `Libs/DFRobot_MGC3130.zip` is vendored without an explicit version note in code
- Impact: library upgrades or bug provenance are hard to track
- Migration plan: record upstream commit/version and document local modifications

## Test Coverage Gaps

**Desktop automation scripts:**
- What's not tested: serial parsing, event mapping, and OS side effects in `PC_Tools/`
- Risk: simple refactors can break live demos silently
- Priority: High

**Firmware integration paths:**
- What's not tested: sensor bring-up, serial output stability, audio output, GIF asset loading
- Risk: hardware regressions only show up during manual bench testing
- Priority: High

---
*Concerns audit: 2026-04-15*
*Update as duplicate trees are cleaned up and fragile paths get test coverage*
