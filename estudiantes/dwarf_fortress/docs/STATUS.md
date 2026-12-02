# Current status — repository review, 2026-12-01

## Observed repository state
- Fork: `ariadnaquijano/ia_o26_proyecto_final`; course upstream: `raya-lucaria/ia_o26_proyecto_final`.
- `main` includes the team proposal `estudiantes/dwarf_fortress/` and mostly unchanged Python/Docker template files. The Python web server in `main.py` is a placeholder, **not** a Dwarf Fortress agent or experiment runner.
- Upstream PR #3, `Propuesta: dwarf_fortress`, was open at this review. Proposal merged/authorized status must be checked again before final submission.
- Development branches `ariadna/pruebas` and `integracion/proyecto-original` are ahead of `main`. Preserve both. They contain diagnostic transport, parser unit tests, read-only game findings and preliminary recipe/action capability catalogs. Most functionality is **not merged** into `main`.
- Course root README says teams are 1–2 unless specially authorized; the team file already names three GitHub accounts. The validator warns for >2 rather than rejecting outright; **professor approval remains required**.
- On-course delivery, `README.md` with `## Cómo correrlo`, `proyecto.toml`, `BITACORA.md`, `LICENSE`, and Docker build are mandatory. Neither the template Docker service nor the placeholder web server constitute a working DFHack demo.

## Evidence from the branch's 2026-11-28 feasibility report
Reported live read-only verification of seven citizens, paused Fortress Mode, inventory types/stack totals, zero manager orders, only a completed wagon, fifteen occupied barrels and no constructed Still or Carpenter. Verified against local source: brew reaction and barrel job definition. The branch also contains parser and mutation-gate unit test **source**; its report states the sandbox could not execute Python.

These findings are **historical, not a claim about today's local game state**. The full production cycle, construction actions, reliable tick advancement/reset, and simulation throughput were not demonstrated. Do not mislabel them as completed.

## Immediate priorities
1. Validate the experimental save is disposable and original timeline preserved; bring up needed buildings manually if necessary.
2. Integrate/review the proven read-only transport from `ariadna/pruebas` with tests; fix any actual errors found by running them on a teammate's Windows computer. Do not blindly merge every historical file.
3. Complete one legitimate brewing + barrel production cycle, measuring actual inputs/outputs and in-game time.
4. Establish bounded tick stepping and safe reset, and a shared observation/action contract.
5. Implement common threshold baseline and shared evaluation harness.
6. Let three strategy tracks develop in parallel only after common contracts and baseline behavior are stable.

## Limitations
No GitHub-side review can execute Dwarf Fortress on teammates' computers. Local DFHack integration, installed versions, save authorization, GUI steps, exact filesystem paths, and real performance must be verified on an actual worker host.

This cleanup branch documents the workflow; it intentionally does not delete old branches, vendor course files or the proposal.
