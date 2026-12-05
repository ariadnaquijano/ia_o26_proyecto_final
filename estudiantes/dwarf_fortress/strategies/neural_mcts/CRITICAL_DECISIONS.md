# Critical decisions

## 2026-12-05 / research/neural-guided-mcts / inherited B head f8706b4

Problem and observed evidence: A oracle UCT and B network-only both beat WAIT on eight development pairs, but online search cannot initialize hidden state from public observations alone. B's frozen checkpoint is public-only and its normalized value represents bounded remaining survival.

Options considered: fabricate a belief state, duplicate a second search implementation, or reuse A's open-loop tree/cloning core and B's model.

Chosen action and why: Reuse A's tree and independent oracle clones with PUCT selection, B's public encoder/model for priors and leaf value, and undiscounted step survival rewards. Convert value from normalized remaining survival to days using the simulator horizon at the leaf. Label all online search `oracle_search_puct`; fallback without a bound simulator is exactly B's network-only decision.

Scientific trade-off and transferability impact: PUCT is a simulator-only oracle benchmark, not an online DFHack policy. The network is public-observation-only, but the read-only adapter cannot execute its non-WAIT actions. Open-loop tree nodes aggregate stochastic states and the network value may be miscalibrated under changed search trajectories.

Changes to code or experiment version: `policy.py`, `cli.py`, `train.py`, PUCT demonstration schema `puct-demo-v1`.

Tests/results: Two C tests and a five-policy smoke passed. On eight development pairs at 24 simulations per decision, PUCT and B network both averaged 58.0 days, A UCT 59.875. PUCT generated 32 actual episodes and 288 root targets in 99.92 seconds. A 40-epoch fine-tune on 213/75 disjoint rows worsened network-only validation mean to 41.625 days; PUCT stayed at 58.0. At 96 matched simulations, PUCT averaged 59.125 days and UCT 59.875, with 35,178 versus 37,211 search transitions. This did not justify replacing B's frozen model.

What remains uncertain or reversible: The eight-pair development comparison is small. The final held-out set is still untouched at this decision. A validated observation-conditioned dynamics sampler would be needed before claiming online transfer.

## 2026-12-05 / research/neural-guided-mcts / final-budget freeze

Problem and observed evidence: Raising both search budgets from 24 to 96 simulations gave PUCT a small 1.125-day mean gain on development validation at roughly five times its measured wall time, while it remained below UCT.

Options considered: more self-training, more exploration tuning, or freeze the existing model and compare all methods on unseen seeds.

Chosen action and why: Freeze B checkpoint SHA-256 `F5869834839FBF32A3794FA4F2D480B77AD61806391DC927848E7A36452C4FD5`, five-action contract and 96 matched simulations for A/C. Run the final 3000–3003 seeds across four scarcity scenarios once. Preserve the negative fine-tuned checkpoint for audit.

Scientific trade-off and transferability impact: More search costs substantial CPU time and does not improve direct game transfer. No held-out result will be used for further tuning.

Changes to code or experiment version: Evaluation configuration only; no simulator changes.

Tests/results: 24- and 96-simulation development pilots above.

What remains uncertain or reversible: Final generalization and confidence intervals await the frozen test run.
