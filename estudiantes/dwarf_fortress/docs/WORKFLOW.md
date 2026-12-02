# Team workflow

## Responsibility
Each member owns a scientific strategy end to end: hypothesis, design, implementation with Codex, tests, experiments, analysis and documented findings. Roles: (A) heuristics/optimization, (B) predictive ML/planning, (C) RL. Ownership names are assigned by the team, not hardcoded here. Shared environment/evaluation work is initially divided into small foundation tasks and later maintained on a rotating basis.

## Branches and PRs — two different destinations
**The fork** `ariadnaquijano/ia_o26_proyecto_final` is the collaborative development location. The **course upstream** `raya-lucaria/ia_o26_proyecto_final` accepts only the proposal PR and final submission PR. The existing upstream proposal PR is still open as of 2026-12-01. Do not mistake internal development PRs for the professor's approval.

For a task: create an issue in the fork (or tracked issue equivalent), branch from the fork's current development base, implement using Codex, run relevant tests, open a PR **against the fork** for teammate review, and merge only after review. Commit and push with each member's own GitHub account.

**Important:** merging internal PRs into the fork's main changes the open upstream proposal PR while that proposal targets the fork's main. Until professor approval, coordinate merging to main or work on a dedicated development branch, and keep the proposal focused. Do not force push or reset main as a cleanup technique.

The official course PR must change only `estudiantes/dwarf_fortress/`; do not include other teams' files or instructor tools. The course validator is run locally using `python herramientas/revisar.py estudiantes/dwarf_fortress` from the fork root. The upstream CI is the authoritative PR check.

## ChatGPT vs Codex
- Team + ChatGPT: research question, design, algorithms, reward/metrics, hypotheses, interpretation and writing acceptance criteria.
- Codex: inspect actual repo, implement scoped issue, debug, test, document evidence and escalate true decisions/blockers.
- GitHub: single shared source of code/design/status, not chat summaries or copied terminal logs.
- ChatGPT cannot see uncommitted local changes or the running game unless files/results are explicitly shared. Ask Codex to publish meaningful status and compact evidence to the branch.

Reusable Codex task:
> Implement issue #N. Read AGENTS.md and relevant docs. Inspect existing code, own implementation and debugging, run appropriate tests, update STATUS with verified results, and report only blockers requiring my decision. Do not change the agreed scientific contract or perform destructive game actions.

## Shared interface and fair experiments
Define and test a common `Observation`, `Action`, `Transition`, `Policy` protocol before separate algorithm development. Use a small mock environment for algorithm tests, explicitly marking results as synthetic, while the real DFHack integration is built. No strategy-specific observation privileges, resets or scoring variants.

Each experiment records: strategy/parameters, git commit, starting scenario identifier and hash if available, game/DFHack/Python versions, machine, simulated ticks, wall time, action/production logs, shortages and final inventories. Evaluate every strategy on common held-out scenarios and rotate machines when feasible. Do not infer identical RNG trajectories solely from save copies.

## Meetings and documentation
At a short periodic review each member reports: hypothesis, verified results, what failed or remains unknown, reusable findings, next experiment. Discuss strategy changes as a team. Implementation stack traces stay with Codex, not in ChatGPT handoffs.

Maintain the mandated course `BITACORA.md` with dates, GitHub login, activity and a valid evidence link/file for tests, training or design not already proved by commits. Never invent evidence. Large datasets, saves and model weights stay external.
