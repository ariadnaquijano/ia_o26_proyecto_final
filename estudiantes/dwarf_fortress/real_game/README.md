# Supervised Dwarf Fortress 53.17 / DFHack real-game integration

This runner uses the REAL Windows game via DFHack; it never calls the simulator's step() to execute real actions.

STATUS: Source committed; NOT verified against a live game. The previous simulator results remain simulator-only.

## Setup

Start the existing Dwarf Fortress + DFHack 53.17-r1 installation, create and load an explicitly disposable save copy, and PAUSE the fortress. From Windows PowerShell in estudiantes/dwarf_fortress:

~~~powershell
$env:DF_ROOT = 'C:\REPLACE\WITH\YOUR\Dwarf Fortress'
Test-Path (Join-Path $env:DF_ROOT 'hack\dfhack-run.exe')
py -3.13 diagnostics/transport.py --df-root "$env:DF_ROOT"
py -3.13 -m unittest real_game.test_runner -v
~~~

The policy-value model needs CPU PyTorch and the checkpoint at artifacts/policy_value/model.pt.

## Read-only previews of all four selected strategies

~~~powershell
py -3.13 -m real_game.runner --policy heuristic --out real_game/results/heuristic_preview.json
py -3.13 -m real_game.runner --policy policy_value --out real_game/results/pv_preview.json
py -3.13 -m real_game.runner --policy mcts --allow-approximation --out real_game/results/mcts_preview.json
py -3.13 -m real_game.runner --policy ga --allow-approximation --out real_game/results/ga_preview.json
~~~

These commands read the real game and run each policy's decision logic. No work orders or time advancement occur. Each output path must be unique.

## Supervised one-step mutation test

Only use an authorized disposable save copy. Use the actual save directory NAME, not the fortress nickname. Start with ONE action and verify it while observing the game.

~~~powershell
py -3.13 -m real_game.runner --policy heuristic --expected-save YOUR_COPY --execute --allow-mutation --authorized-copy --steps 1 --out real_game/results/heuristic_real_001.json
~~~

For bounded time advancement, add --advance-ticks 1200 --wall-timeout 60, which uses the preexisting diagnostics/advance.ps1 watchdog and internal auto-pause. Begin with one controlled test.

Workorder invocation means an order was SUBMITTED; it does not establish that a job was started or completed. Compare manager orders, stock, and game time before and after. Never run multiple controllers against one live fort.

Other policies use --policy policy_value, --policy mcts, or --policy ga; both mcts and ga also require --allow-approximation. An unimplemented action is refused before a multi-action burst is executed.

## Contract differences and blockers

- Heuristic: original portable observation-only algorithm; WAIT, BREW, MAKE_BARREL.
- Policy-value: original portable observation-only network; needs checkpoint.
- MCTS: original algorithm depends on cloning hidden simulator state. Real mode uses an APPROXIMATE reconstructed simulator and must be labeled model-based MCTS, not oracle MCTS.
- GA: original genetic policy requires richer simulator observations and 9 order types. The real projection estimates unmeasured accessibility, soil, difficulty, pending jobs, and agricultural capacity. It is NOT equivalent to training.
- Only WAIT, BREW and MAKE_BARREL are implemented as ordinary game commands. Other GA actions, such as GATHER_FOOD, EXPAND_FARM and construction, are deliberately blocked rather than silently substituted. This prevents full GA deployment until real DFHack designations are implemented and tested.
- Real game actions cannot be verified remotely; a local live test is still required.
- To compare survival, restore identical baseline copies and track original dwarf IDs. This runner does NOT reset the fortress automatically.

Next: validate live workorder API on a disposable fort, extend real observability, and implement ordinary map designations for GA without cheats or resource spawning.
