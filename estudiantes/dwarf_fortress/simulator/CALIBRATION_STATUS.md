# Calibration phase 1 status — 2026-12-04

## Verified live read-only status

The local `DF_ROOT` installation responded from `hack/dfhack-run.exe`. DF `v0.53.17 win64 ITCH` and DFHack `53.17-r1` reported a loaded, paused Fortress Mode game. The detailed snapshot recorded year 5/tick 16801, a matching global year tick, 7 current living citizen IDs, 744 item IDs, 0 manager orders and 1 building. The latest evidence file is `results/measurements/status_v3_20261204T173315487874Z.json` (local, Git ignored); it also records world folder `region2` and status for 28 loaded units. No game time advanced.

## Limits

The probe observes flags and containment, not actual path access, direct eating/drinking events, completed job history, or job start/finish ticks. Its currently living citizen roster is a baseline, not an independently verified embark roster. Year rollover and comparison are tested with synthetic fixtures; no live rollover was observed. No consumption or production rate has been accepted into the calibration CSV.

## Next human gate

When ready for a controlled trial, identify the **disposable** loaded fortress save and authorize a specific manually supervised time advance with a maximum tick/time limit and pause/abort operator. Then capture named before/after snapshots using `CALIBRATION_GUIDE.md`. The smallest next trial is one short idle interval with independent logging of food/drink events and all stock flows.
