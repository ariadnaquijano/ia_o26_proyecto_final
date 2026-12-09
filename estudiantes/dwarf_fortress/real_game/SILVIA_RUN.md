# Silvia multiscenario GA trials

The recovery branch combines the multiscenario genome and adapter from
`da955c8` with the Windows DFHack runner from `bad60be`. The latter includes
the Hermy evidence at `babf33f`. Use `--policy ga_multi` for the evolved
multiscenario genome. The existing `--policy ga` selects the older genome.
Python 3.12.10 and the standard library suffice for this workflow.

Silvia's running game reported Dwarf Fortress v0.53.17 win64 ITCH and DFHack
53.17-r1 via the client under `DF_ROOT`. Starting through `hack\launchdf.exe`
from that directory brought up the game and client connection.

## Baseline

The remote history contains observations, action records, and source hashes,
but no Hermy fortress save. The original `region3` embark was never saved as
an active fortress according to [the Hermy handoff](RESUME_HERMY.md). The
later `test2` copy was a different embark. Silvia's standard save location
under `%APPDATA%\Bay 12 Games\Dwarf Fortress\save` initially held only an empty
`current` directory.

For a new Silvia baseline, save the paused starting fortress and return to
the title menu. Preserve the saved baseline and use
`prepare_hermy_copy.ps1 -SourceName <baseline> -TargetName <trial>` to
make and hash-check a disposable copy. Load the copy in Fortress Mode and
record the copy manifest, world and embark settings, and initial game clock.
Use a fresh verified copy for independent replications. A new embark differs
from Hermy's in world, geography, starting stock, and fortress history.

## Run from the team directory

```powershell
python -u -m real_game.runner --policy ga_multi --allow-approximation --expected-save $trial --out real_game/results/silvia_preview.json
python -u -m real_game.runner --policy ga_multi --allow-approximation --expected-save $trial --execute --allow-mutation --authorized-copy --steps 1 --advance-ticks 2400 --wall-timeout 600 --site-plan $plan --site-ledger $ledger --out real_game/results/silvia_smoke.json
```

Set `$plan` to a save-bound site plan with inspected positions for this
embark and `$ledger` to a fresh designation ledger path. See
[site-plan format](HERMY_RUN.md). Use two game days (2,400 ticks) per
decision. Review the smoke checkpoint for submitted actions, exact tick
advancement, and a paused post-action observation. Use a fresh trial copy
with a new ledger for a 12-decision run from the same baseline.

The runner prints actions, stock, and tick progress and checkpoints its
trial JSON and GA order journal as it goes. The report records requests
constrained by absent workshops or missing site actions. Keep a bounded
archive of completed measurement logs and provenance off the machine.
Submission, inventory change, and observed job completion are distinct
measurements. The fixed genome was evolved offline.
