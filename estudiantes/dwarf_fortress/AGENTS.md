# Instructions for Codex and other coding agents

Scope: this file governs work inside `estudiantes/dwarf_fortress/`.

## Objective and authority
Build a reproducible research project comparing policies for food/drink inventory and capital investment in Dwarf Fortress. The three strategy tracks are **heuristics/optimization**, **predictive modeling/planning**, and **reinforcement learning**. The team owns mathematical objectives and scientific decisions; the coding agent owns implementation details and debugging within an approved task.

Read `docs/PROJECT.md`, `docs/STATUS.md`, and `docs/WORKFLOW.md` before relevant changes. The actual repository and executed tests are authoritative; historical chat statements are not live verification. Never claim that a test has passed unless you ran it.

## Repository and course constraints
- This is a **fork of the course submission repository**, not a standalone software repository.
- Modify ONLY `estudiantes/dwarf_fortress/` for any PR intended for the course upstream. Do not touch instructor-owned `herramientas/`, `plantilla/`, root README, or CI.
- Keep `proyecto.toml`, `README.md` with heading `## Cómo correrlo`, `BITACORA.md`, `LICENSE`, and a buildable Dockerfile or Compose configuration for final submission.
- Keep game installations, saves, credentials, datasets, model weights, generated logs, dependencies, and files exceeding course size limits out of Git. Never commit personal absolute paths. Use local `DF_ROOT` configuration.
- The professor's submission instructions take precedence over these engineering conventions. Three-person teams require professor approval.

## Implementation protocol
1. Work from an issue with a single clear objective, acceptance criteria, and explicit non-goals.
2. Inspect existing files before writing code. Reuse and adapt proven modules; do not restart working subsystems.
3. Keep shared observation/action contracts stable. Do not change reward functions, test scenarios, or common metrics unilaterally.
4. Build each strategy behind the same policy interface. No separate DFHack client or independent scoring implementation per strategy.
5. Add targeted unit/regression tests; run them and fix failures where access permits. Diagnose errors yourself using actual source, runtime and logs.
6. Avoid unrelated refactors, speculative APIs, unnecessary dependencies, and broad game research.
7. Update `docs/STATUS.md` only with evidenced findings and `docs/DECISIONS.md` only for actual approved decisions.

## Game safety and test integrity
- Target DF Classic 53.17 / DFHack 53.17-r1 initially, but revalidate actual local versions.
- Read-only inspection is preferred first. For mutating tests require an explicitly authorized disposable fortress/save, preflight checks, bounded execution and a safe pause or stop path.
- Never edit the game installation, overwrite original saves, spawn resources, or bypass normal labor/production mechanics.
- Distinguish **source-verified**, **unit-tested**, **live-verified**, **blocked**, and **unknown**.
- Never confuse a successfully queued manager order with completed production, or total container count with available empty containers.
- Run and report real-game tests separately from mock/synthetic tests.

## When to ask the team
Only escalate when permissions, an actual manual game action, a missing environment prerequisite, conflicting research requirements, or a material architectural decision prevent progress. Give concise evidence, attempted solutions, alternatives, and the exact decision needed. Don't send raw debugging transcripts for the team to interpret.

## Completion report
Every completed task should state: changes, tests actually run, what is verified, remaining limitations, and any decisions needed. Keep related changes on a task branch and submit a reviewed PR rather than pushing directly to the shared main branch.
