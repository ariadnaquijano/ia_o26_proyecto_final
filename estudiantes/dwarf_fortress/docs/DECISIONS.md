# Decision log

## 2026-12-01 — Project goal and team strategy (agreed in team discussion)
- Narrow scope from GDP maximization to inventory management plus productive-capacity investment.
- Study three parallel decision approaches: heuristics/optimization, predictive ML/planning, and reinforcement learning; consider hybrid policies only after comparable evaluations.
- Use one shared environment, objective, and evaluation protocol. Codex handles implementation and debugging; the team and ChatGPT handle strategic design, mathematics and interpretation.
- Continue initial DF Classic 53.17 / DFHack 53.17-r1 integration on native Windows; WSL/Linux is optional and unverified by this project.
- Prioritize verified game transitions over speculative infrastructure or algorithms.

## Review pending
- Team to confirm professor approval of three members and exact upstream proposal status.
- Team to approve cleanup PR and decide whether/when to merge it given the open upstream proposal.
- Team to select specific strategy owners, the observation/action contract, episode horizon, reward components and common evaluation scenarios.
- Team to determine a final demonstrable Docker-compatible deliverable that satisfies the course validation without pretending Dwarf Fortress itself can run headlessly in the provided template.
