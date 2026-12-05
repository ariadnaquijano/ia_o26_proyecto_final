# Frozen 3100 comparison: execution handoff (2026-12-05)

## Status and scientific conclusion

The frozen final comparison is **incomplete**: 3 of 80 episodes are valid and 77 are missing. There is no defensible best-performing strategy, UCT–PUCT comparison, network–threshold conclusion, or final-seed research recommendation yet. The three available results all concern one scenario and one seed; they must not be treated as a completed comparison. The earlier 3000–3003 run used defective PUCT code and is diagnostic only.

The laptop was not used for the remaining search workload. At preflight it had 7.46 GB total and 1.96 GB available RAM, 20.7% sampled CPU use, and 90.2 GB free disk. No training Python process was observed. Several prior unexpected shutdowns and five archived NUL-filled episode files remain unexplained. A 1 GB worker cap would leave little host headroom. The safe next execution location is Lud with at least 4 GB available RAM and a non-synchronized artifact directory.

## Verified artifacts and configuration

- Selected original B checkpoint: `policy_value/model.pt`, SHA-256 `f5869834839fbf32a3794fa4f2d480b77ad61806391dc927848e7a36452c4fd5` (matches recorded provenance).
- Unselected v2 checkpoint: `neural_mcts/improved_v2.pt`, SHA-256 `8cc6c8e68dc93e4fd3893e0c7f55d0e029f73850fa09b93a55c0967b27d5843a`.
- A demonstrations: 32 files, 288 parsed rows. C v2 demonstrations: 32 files, 278 parsed rows. No parse failures in the artifact audit.
- Final manifest: `evaluate_final_3100_manifest.json`; seed start 3100; checkpoint hash as above; 96 simulations; depth 12; 0.25 simulator years = 84 days; 7-day decisions; five fixed actions. Its three completed keys agree with the three files. A zero-new-episode `--resume --max-episodes 3` invocation skipped all three and exited successfully. That invocation recorded `max_episodes: 3` in the manifest; the full command may resume with `--max-episodes 80` because the resume validator checks the frozen experiment parameters, while permitting a larger completion cap.
- The separate `evaluate_final_manifest.json` and all 3000-series episode files are excluded. The five damaged 3100 files remain preserved with `.corrupt-after-restart` suffixes.
- Regression tests: simulator 44/44, pure MCTS 4/4, policy–value 3/3, PUCT 2/2. The controller dry run passed and selected the 3100 final job. The execution path starts a single local Python child process, sets a wall limit, and carries a 1024 MB worker RSS cap on this laptop.

## Exact completed and missing inventory

Scenarios: `scarce_food`, `scarce_drinks`, `container_shortage`, `combined_scarcity`. Policies: `wait`, `threshold`, `network`, `uct`, `puct`. Seeds: 3100–3103. Each scenario/seed pair requires all five policies.

| Scenario | Seed | Completed | Missing |
|---|---:|---|---|
| scarce_food | 3100 | wait, threshold, network | uct, puct |
| scarce_food | 3101–3103 | none | all five at each seed (15) |
| scarce_drinks | 3100–3103 | none | all five at each seed (20) |
| container_shortage | 3100–3103 | none | all five at each seed (20) |
| combined_scarcity | 3100–3103 | none | all five at each seed (20) |

The three observed survival times are scarce-food/3100 WAIT 30 days, threshold 22 days, and network 30 days. None survived to the 84-day horizon. These are descriptive single-pair observations only; no cross-policy performance claim follows.

## Required completion and analysis

Run the exact bounded Lud command in [LUD_FOLLOWUP.md](LUD_FOLLOWUP.md). Resume if the 30-minute cap ends. On completion, require all 80 unique keys and parseable files; verify scenario, seed, policy, checkpoint hash, 96-simulation/depth-12 manifest limits, and absence of 3000-series keys. Only then report mean, median, sample standard deviation, range, and 84-day survival fraction by policy and scenario; paired survival differences on the 16 scenario/seed pairs; mean shortages, rejected actions, search transitions, wall/CPU time; and UCT/PUCT transition and execution-time ratios. Four seeds per scenario provide weak uncertainty estimates, and horizon survivors are right censored. Oracle UCT/PUCT clone hidden simulator state; WAIT, threshold, and network decisions use the portable observation interface. The simulator has not been calibrated against actual game survival.

Further neural fine-tuning is not justified before this held-out comparison. After completion, judge any PUCT advantage against paired variability and search cost. The five-action vocabulary cannot directly gather food or expand farms, and simulator-to-game transfer may be a larger bottleneck than more model training. Do not train or tune on these held-out seeds.
