# Silvia handoff

This repository includes the disposable Dwarf Fortress fortress used for the
genetic-algorithm test:

`real_game/test_worlds/test2/`

It is the Hermy `test2` save at Dwarf Fortress 53.17 / DFHack 53.17-r1.
The SHA-256 of `world.sav` is:

`14D27827A2B1399DC7798B6E1B214E897D111CEAA1BC7958098BF9938F38990A`

## Prepare Silvia

1. Install the same Dwarf Fortress and DFHack versions.
2. Copy the complete `test2` directory into Silvia's Dwarf Fortress save
   directory. On Windows this is normally
   `%APPDATA%\Bay 12 Games\Dwarf Fortress\save\test2`.
3. Keep the repository copy as the source baseline. Run experiments on a copy
   of `test2`, never on the baseline itself.
4. Set `DF_ROOT` to the Silvia Dwarf Fortress installation directory.

From `estudiantes/dwarf_fortress`:

```powershell
py -3.13 -m unittest real_game.test_runner real_game.test_site_actions -q
py -3.13 -m real_game.runner --policy ga --allow-approximation --out real_game/results/silvia_ga_preview.json
```

For a live run, first load the copied fortress in DFHack, pause it, and verify
the save directory. Then follow `real_game/HERMY_RUN.md`; the runner requires
an explicit disposable-copy name before mutation.

The Python simulator needs only Python 3.10+ and the standard library. The
optional policy-value and neural-MCTS paths require the pinned dependencies in
their respective `requirements.txt` files. Do not copy `.venv`, game
installations, credentials, or local result logs between machines.
