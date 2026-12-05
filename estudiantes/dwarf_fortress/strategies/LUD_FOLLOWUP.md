# Optional Lud follow-up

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
