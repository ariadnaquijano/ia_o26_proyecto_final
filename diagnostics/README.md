# Read-only probe

Set `DF_ROOT` to the local installation. Run `python diagnostics/transport.py` (or add `--df-root PATH`) from the repository; this only reads a snapshot. Run `python -m unittest discover -s diagnostics -p 'test_*.py'` for parser/safety tests. The repository venv and `py` launcher were unavailable from the current sandbox, so execution is unverified. The live read-only Lua equivalents and raw outputs are in `research/FEASIBILITY.md`.

For a live experiment, first identify and authorize a disposable timeline, verify exact game version and paused Fortress Mode, and capture a full before snapshot. No mutating script is provided until these prerequisites and the exact barrel job identifier are confirmed. Write experiment records as JSONL with command, stdout, stderr, version, save identity, wall time, frame counter, year/tick and before/after stock and job state. Keep large logs out of Git.
