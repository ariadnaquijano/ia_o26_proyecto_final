# Migration status — 2026-12-05

**State:** PR #11 merged into the team's `main` at `b485b01fa96b7c5476589fc81684923c76680f98`; PR #12 merged the status follow-up at `35d10a29c1ba5b38bcb80acf189ffdfe552d42f9` (starting main: `c9cc009`). This final audit correction itself creates a later main commit, so obtain the current final main SHA with `git ls-remote origin refs/heads/main`; a file cannot contain the SHA of its own commit.

## Git preservation

- First verified GitHub backup: `research/recovery-hardening` at `17c08c18a351a39cac3647cb9347725694415076`.
- Consolidation branch: `migration/consolidate-2026-12-05`, created from `origin/main` at `c9cc009`.
- Branches incorporated by ancestry: `ariadna/heuristica`, `ariadna/red-neuronal`, `research/alphazero-foundation`, `research/mcts-pure`, `research/policy-value-net`, `research/neural-guided-mcts`, `research/recovery-hardening`.
- PRs #8, #9 and #10 were already merged into `research/alphazero-foundation`; PR #11 merged the consolidation into team `main` at `b485b01`. PR #5 remains open and draft; its foundation work is included through ancestry, without replaying duplicate commits.
- Other origin branches retained: `ariadna/bitacora`, `ariadna/integracion-pruebas`, `ariadna/pruebas`, `chore/clean-workflow-foundation`, `chore/reconcile-course-layout`, `feat/portable-policy-contract`, `feat/read-only-calibration`, `integracion/proyecto-original`, plus the incorporated branches listed above. No branch was deleted.
- Exact older local feature commits were additionally pushed as `migration/local-portable-policy-contract` (`d603684`) and `migration/local-read-only-calibration` (`fc68f71`). The audit `git log --branches --not --remotes` then returned no commits.
- No `integration/real-dwarf-three-strategies` branch appeared in local branches, worktrees, reflogs or fetched `origin` refs. Existing read-only DFHack adapter and diagnostics are in the consolidation.
- Existing worktrees and source branches remain in place. No resets, force pushes or cleaning were used.

## Included components

Shared simulator, portable observation/action contract, read-only DFHack adapter and calibration tools; Ariadna's selected heuristic parameters and independent supervised neural policy; Ben's self-contained RL Agent C (embedded 2,000-state greedy Q policy in `rl/agente_c.py`); pure MCTS, policy–value net and neural-guided MCTS; tests, reports, scripts and research documentation. The trained model and demonstration copies are in `estudiantes/dwarf_fortress/artifacts/`, with per-file SHA-256 in `artifacts/SHA256SUMS.txt`.

Checkpoint SHA-256:

| Repository path under `artifacts/` | SHA-256 |
| --- | --- |
| `policy_value/model.pt` | `f5869834839fbf32a3794fa4f2d480b77ad61806391dc927848e7a36452c4fd5` |
| `policy_value/smoke.pt` | `c8109d198dda292691fcb10eb3b4e350de104ded11023b25b3eb70bea8f22e8c` |
| `neural_mcts/improved.pt` | `591b7ed2277286f99dc51563259bb20ab28d1cd15fd84d377afe87ac3df42b74` |
| `neural_mcts/improved_v2.pt` | `8cc6c8e68dc93e0c7f55d0e029f73850fa09b93a55c0967b27d5843a` |

These files came from the sibling `dwarf_research_artifacts` directory. Its full 511-file contents were backed up locally as `.migration_backup/dwarf_research_artifacts.zip` (SHA-256 `755183dfa2dcaa02e8738f274ccc5ef01ab90d408fedf5c31ded4384894f93be`, 532,688 bytes). **This ZIP has not been uploaded and must be transferred manually** if the detailed per-seed evaluations, resume metadata and manifests are needed. The ZIP includes old absolute paths and logs, so it is not for the public repository. The untracked legacy simulator output and strategy runbook were also copied under `.migration_backup/`; the six non-sensitive result files are additionally committed as `artifacts/legacy_threshold_42/`. Ignored `.pyc` files remain only in the local backup and are regenerable.

No separate RL Q-table pickle or supervised neural-network checkpoint was found in the inspected project and research artifact directories. Agent C's operational policy is embedded in source. The supervised neural-network code and evaluation reports are preserved, but its trained weights require a separate search/transfer if they exist on another machine.

## Validation on the old laptop

- Parsed 68 Python source files with `ast.parse`.
- Imported `dwarf_sim.portable`, MCTS, policy–value, neural MCTS and heuristic policy classes and initialized one portable simulator with seed 42: observation schema 1, seven citizens.
- `test_portable.py`: 4 tests passed in 0.054 seconds.
- PyTorch checkpoint loading and Ariadna's supervised neural import could not run in the existing virtual environment: PyTorch is absent or incomplete and NumPy is absent. No dependency installation, training, game launch or long simulation was attempted.
- A read-only live DFHack connection was not run because this is a migration, not a game session.
- Independent clean checkout of merged remote `main` at `b485b01`: required source and checkpoint paths present; 108 artifact hashes verified; simulator, MCTS, policy–value, neural MCTS, heuristic, RL Agent C and read-only adapter imported; simulator reset passed; 4 portable unit tests passed.

## New laptop work

Follow `NEW_LAPTOP_SETUP.md`. Verify checkpoint loading, the supervised neural policy and the read-only DFHack probe on the new laptop. Real action execution, bounded time advancement, reset/restore and three-strategy real-game experiments remain unfinished. The next development command from a clean `main` clone is `git switch -c integration/real-dwarf-three-strategies`.
