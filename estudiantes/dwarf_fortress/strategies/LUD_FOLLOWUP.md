# Optional Lud follow-up

## Verified 2026-12-05 handoff

The laptop preflight found 1.96 GB available RAM and prior repeated unexpected shutdowns. The 3100 manifest contains exactly three valid `scarce_food`/3100 episodes (`wait`, `threshold`, `network`); 77 remain. All 53 simulator/strategy tests passed. The checkpoint hashes below match. A zero-new-episode resume check preserved the three results and a launcher dry run selected the correct 3100 job. See [FINAL_3100_REPORT.md](FINAL_3100_REPORT.md) for the full inventory. The exact next experiment is **completion of the frozen evaluation**, not additional training. Stop after 80 validated episodes; do not adjust policies or search settings from intermediate outcomes.

On Lud, copy the whole existing external artifact directory, including the three valid 3100 files and five archived corrupt files, to a non-synchronized local path. Check out `research/neural-guided-mcts`; use the existing pinned environment or install `strategies/neural_mcts/requirements.txt`. Confirm at least 4 GB free RAM, no other heavy Python worker, and both hashes before running. With a Windows Lud checkout at its worktree root and a local artifact copy:

```powershell
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
$artifacts = 'D:\dwarf_research_artifacts'
$python = '.venv\Scripts\python.exe'
& $python estudiantes/dwarf_fortress/strategies/RECOVER_ARTIFACTS.py --artifacts $artifacts
(Get-FileHash -Algorithm SHA256 "$artifacts\policy_value\model.pt").Hash
(Get-FileHash -Algorithm SHA256 "$artifacts\neural_mcts\improved_v2.pt").Hash
& $python estudiantes/dwarf_fortress/strategies/neural_mcts/cli.py evaluate --artifacts $artifacts --checkpoint "$artifacts\policy_value\model.pt" --split final --seed-start 3100 --eval-seeds 4 --max-episodes 80 --max-search-sims 96 --depth 12 --years 0.25 --max-wall-seconds 1800 --max-memory-mb 2048 --resume
& $python estudiantes/dwarf_fortress/strategies/neural_mcts/cli.py report --artifacts $artifacts --split final --seed-start 3100
```

The expected hash output is `F5869834839FBF32A3794FA4F2D480B77AD61806391DC927848E7A36452C4FD5` and `8CC6C8E68DC93E4FD3893E0C7F55D0E029F73850FA09B93A55C0967B27D5843A`, respectively. The evaluator is a single process with a 30-minute wall cap and 2 GB RSS cap on Lud. If it ends partially, repeat the same evaluate command; `--resume` skips valid saved episodes. Measure throughput before granting another 30-minute session. The expected information gain is the matched survival and search-cost comparison across the 16 scenario/seed pairs. Stop for artifact validation failure, sustained memory pressure, repeat crash, or configuration mismatch. Once all 80 pass verification, analyze the result once without tuning on these seeds.

First complete the frozen 3100–3103 comparison; no further model training is justified by the current development evidence. If the laptop remains unstable, copy the **existing external artifacts** to a non-synchronized local directory on Lud without altering original files. Verify SHA-256 of `policy_value/model.pt` (`f5869834839fbf32a3794fa4f2d480b77ad61806391dc927848e7a36452c4fd5`) and `neural_mcts/improved_v2.pt` (`8cc6c8e68dc93e4fd3893e0c7f55d0e029f73850fa09b93a55c0967b27d5843a`). Preserve the three valid 3100 JSON files and the five archived corrupt files.

Use C branch `research/neural-guided-mcts` after recovery hardening is pushed. The scientific goal is a matched 96-simulation UCT/PUCT, network-only, threshold and WAIT comparison on four scarcity scenarios and seeds 3100–3103, with the original B checkpoint frozen. Budget at most 30 minutes for the remaining 77 policy episodes; measure actual throughput before increasing the cap. Use one CPU worker, `OMP_NUM_THREADS=1`, and at least 4 GB available RAM. The previous PUCT development pilot used about 181 MB worker RSS; host load and OS cache still require headroom. Keep outputs outside any synchronized directory.

On Windows Lud, install Python 3.13 and pinned dependencies from `strategies/neural_mcts/requirements.txt` in a project-local virtual environment. From the C worktree root:

```powershell
$env:OMP_NUM_THREADS = '1'
$env:MKL_NUM_THREADS = '1'
$artifacts = 'D:\dwarf_research_artifacts'
& '.venv\Scripts\python.exe' estudiantes/dwarf_fortress/strategies/RECOVER_ARTIFACTS.py --artifacts $artifacts
& '.venv\Scripts\python.exe' estudiantes/dwarf_fortress/strategies/neural_mcts/cli.py evaluate --artifacts $artifacts --checkpoint "$artifacts\policy_value\model.pt" --split final --seed-start 3100 --eval-seeds 4 --max-episodes 80 --max-search-sims 96 --depth 12 --years 0.25 --max-wall-seconds 1800 --max-memory-mb 2048 --resume
& '.venv\Scripts\python.exe' estudiantes/dwarf_fortress/strategies/neural_mcts/cli.py report --artifacts $artifacts --split final --seed-start 3100
```

Stop if artifacts fail validation, worker RSS rises persistently, the process repeatedly crashes, or results show a configuration mismatch. Compare the paired outcomes once; do not tune on these final seeds. The oracle searches do not directly transfer to DFHack. A later training experiment should be proposed only after examining the frozen comparison and the shared action-space limitation.
