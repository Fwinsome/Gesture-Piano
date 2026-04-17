---
phase: 05
slug: first-run-demo-finish
status: approved
nyquist_compliant: true
wave_0_complete: true
created: 2026-04-16
---

# Phase 05 - Validation Strategy

> Per-phase validation contract for feedback sampling during execution.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | Python `unittest` |
| **Config file** | none |
| **Quick run command** | `python D:\Gesture\gesture-piano-core\tools\validation\phase5_docs_test.py` |
| **Full suite command** | `powershell -Command "& { python D:\Gesture\gesture-piano-core\tools\validation\phase5_docs_test.py; if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }; python D:\Gesture\gesture-piano-core\tools\validation\phase5_demo_test.py }"` |
| **Estimated runtime** | ~2 seconds |

---

## Sampling Rate

- **After every task commit:** Run `python D:\Gesture\gesture-piano-core\tools\validation\phase5_docs_test.py`
- **After every plan wave:** Run the full suite command
- **Before `$gsd-verify-work`:** Full suite must be green
- **Max feedback latency:** 5 seconds

---

## Per-Task Verification Map

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| 05-01-01 | 01 | 1 | SET-01 | T-05-01 | One concise GarageBand guide exists for first sound | unit | `python D:\Gesture\gesture-piano-core\tools\validation\phase5_docs_test.py` | yes | green |
| 05-01-02 | 01 | 1 | SET-02 | T-05-02 | README points clearly to the first-run guide | unit | `python D:\Gesture\gesture-piano-core\tools\validation\phase5_docs_test.py` | yes | green |
| 05-02-01 | 02 | 2 | SET-01 | T-05-03 | Demo runbook exists and references the expected preflight commands | unit | `python D:\Gesture\gesture-piano-core\tools\validation\phase5_demo_test.py` | yes | green |
| 05-02-02 | 02 | 2 | SET-02 | T-05-04 | Phase 5 validation doc exists and README points to demo-prep path | unit | `python D:\Gesture\gesture-piano-core\tools\validation\phase5_demo_test.py` | yes | green |

*Status: pending / green / red / flaky / manual*

---

## Wave 0 Requirements

Existing infrastructure covers all automatable Phase 5 requirements.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| First sound in GarageBand on the real Mac | SET-01 | Requires the actual Mac host, virtual MIDI port, and GarageBand | Follow `docs/first_run_garageband.md` exactly and confirm the chain reaches first sound. |
| Demo-prep flow feels reliable in practice | SET-02 | Requires a real rehearsal with hardware and host app | Walk `docs/demo_runbook.md` before a real demo and confirm the sequence is fast and low-ambiguity. |

---

## Validation Sign-Off

- [x] All tasks have automated verification or a clearly documented manual-only justification
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all missing automatable references
- [x] No watch-mode flags
- [x] Feedback latency < 5s
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** approved 2026-04-16
