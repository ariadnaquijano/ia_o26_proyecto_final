# New Windows laptop setup

Use a clean clone of the team's fork. Install 64-bit Python 3.11 from python.org first; `py -3.11 --version` must work. Python 3.11 supports the project's pinned NumPy 1.26.4 and PyTorch 2.6.0 dependencies. Do not copy the old virtual environment.

```powershell
git clone https://github.com/ariadnaquijano/ia_o26_proyecto_final.git
Set-Location .\ia_o26_proyecto_final
git switch main
git pull --ff-only origin main
py -3.11 -m venv .venv
$Python = (Join-Path (Get-Location) '.venv\Scripts\python.exe')
& $Python -m pip install --upgrade pip
& $Python -m pip install numpy==1.26.4 torch==2.6.0 psutil==7.2.2
Set-Location .\estudiantes\dwarf_fortress\simulator
& $Python -m unittest discover -s tests -v
Set-Location ..\..\..
```

The simulator itself needs only the standard library. The model checkpoints and MCTS demonstration JSONL files are in `estudiantes/dwarf_fortress/artifacts/`; check them against `artifacts/SHA256SUMS.txt`. If restoring the complete local research ZIP, extract it to a configurable location and set `$env:DWARF_RESEARCH_ARTIFACTS` to that directory. The ZIP contains manifests, progress metadata and per-seed evaluations that are not in GitHub. See `MIGRATION_STATUS.md` for its hash and transfer status.

From the repository root, load the three primary strategies without running an experiment:

```powershell
$env:PYTHONPATH = ((Resolve-Path '.\estudiantes\dwarf_fortress\simulator').Path + ';' + (Resolve-Path '.\estudiantes\dwarf_fortress\strategies').Path)
& $Python -c "from mcts.policy import PureMCTSPolicy; print(PureMCTSPolicy)"
& $Python -c "from policy_value.policy import PolicyValuePolicy; p=PolicyValuePolicy('estudiantes/dwarf_fortress/artifacts/policy_value/model.pt'); print(type(p).__name__)"
& $Python -c "from neural_mcts.policy import NeuralGuidedMCTSPolicy; p=NeuralGuidedMCTSPolicy('estudiantes/dwarf_fortress/artifacts/policy_value/model.pt'); print(type(p).__name__)"
```

For a read-only connection to an installed DFHack instance, set the game location on the new machine. Start the game yourself, load a disposable fortress and pause it. Do not copy the old game's binaries or save files from GitHub.

```powershell
$env:DF_ROOT = 'D:\Games\Dwarf Fortress' # change to your installation
Test-Path (Join-Path $env:DF_ROOT 'hack\dfhack-run.exe')
Set-Location .\estudiantes\dwarf_fortress\simulator
& $Python -m dwarf_sim real-probe --df-root $env:DF_ROOT --out .\results\migration_real_snapshot.json
```

Continue real-game integration from `simulator/REAL_GAME_INTEGRATION.md` and `simulator/CALIBRATION_STATUS.md`. The current adapter is read-only; action execution, time advancement and reset/restore remain unfinished. The next safe development command from the repository root is `git switch -c integration/real-dwarf-three-strategies`.
