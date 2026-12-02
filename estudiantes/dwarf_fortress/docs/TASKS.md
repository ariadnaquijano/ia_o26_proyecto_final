# Shared task queue

GitHub Issues returned HTTP 410 (disabled in this fork) during setup on 2026-12-01. Use this file as a small temporary task queue. Every task below is **not yet implemented**. Assign owners in your team, work on task branches, and open internal PRs in the fork. Do not open an upstream submission PR for each task.

## F0 — Consolidate transport and run tests
**Owner:** unassigned. **Status:** proposed.
Review `ariadna/pruebas` and `integracion/proyecto-original`; selectively integrate read-only DFHack transport and its output/parser tests, run on local Windows via `DF_ROOT`, document actual results.
**Done when:** real unit tests pass or blockers are precisely documented; no personal paths or game files added; original saves unchanged.
**Non-goal:** implement agents or mutate game.

## F1 — Verify one complete, bounded real-game transition
**Owner:** unassigned. **Status:** blocked on F0 and authorized disposable save.
On an experimental timeline, verify a completed Still and Carpenter, run one legitimate brewing order and later one barrel order, record input/output stack units, container occupation, job completion, and in-game time. Test bounded pause and safe rollback/reset separately.
**Done when:** a reproducible experiment report shows verified completed production, not just an accepted order. Game paused; master save untouched.
**Non-goal:** training.

## F2 — Agree shared policy contract and evaluator
**Owner:** unassigned. **Status:** blocked on F1.
Jointly approve typed observations/actions/transitions, missing data rules, action mask, a threshold baseline and common metrics. Use a tiny mock for deterministic tests but mark those results as synthetic. Implement an evaluation protocol and capture scenario, versions, git SHA, machine, tick budget and metrics.
**Done when:** baseline and common interface pass tests, and a real-game run is demonstrated when feasible.
**Non-goal:** changing scientific objective without team decision.

## S1 — Heuristics and optimization
**Owner:** unassigned. **Status:** waiting on F2.
Hypotheses: fixed vs adaptive inventory thresholds, bottleneck-aware investment, limited-horizon planning. Use shared evaluator and report compute cost, shortages and resources consumed.

## S2 — Predictive ML / planning
**Owner:** unassigned. **Status:** waiting on F2.
Hypotheses: learned demand, delay and yield forecasts improve inventory decisions. Begin with interpretable/low-data models, evaluate on held-out trajectories and separate predictive accuracy from decision utility.

## S3 — Reinforcement learning
**Owner:** unassigned. **Status:** waiting on F2 and measured throughput.
Hypotheses: experience-based policy can improve inventory/investment decisions. Start with compact discrete formulations; measure experience cost; do not assume deep RL is practical. If using surrogate, evaluate final policies on the real game.

## Integration / academic submission
Keep the professor's proposal PR and course validation untouched. The fork's main is the source branch of upstream proposal PR #3, currently open. Review and coordinate changes to main until that PR is merged or the professor confirms a safe route. Three-person team requires professor approval. Later design an honest, buildable Docker demo (e.g. offline replay/benchmark) if the running game cannot be containerized; agree any substitute with professor and do not claim it controls Dwarf Fortress without a real connection. Maintain required `README.md`, `proyecto.toml`, `BITACORA.md`, license and evidence.
