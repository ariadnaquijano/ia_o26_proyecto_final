# Project definition

## Research question
Can policies that anticipate demand and invest in productive capacity maintain reliable food/drink supply more efficiently than reactive inventory thresholds in Dwarf Fortress?

## Common task
Manage a bounded set of fortress resources: drink units, edible food units, brewable plants, seeds, logs, usable empty containers, and limited production capacity. Initially use one controlled small fortress and fixed background policy for non-target subsystems.

Potential investment actions (ONLY once verified in game): manufacture extra containers, expand farming, and construct additional productive workshops. Production actions (ONLY once verified) include bounded brewing and barrel work orders. The agent does not control the whole game, optimize GDP, trade, military or welfare in phase 1.

## Strategy tracks
1. **Heuristics and mathematical optimization:** fixed schedules, base-stock/threshold control, capacity bottleneck policies, finite-horizon planning.
2. **Predictive ML and planning:** consumption/yield/delay prediction (simple regressors first; neural networks if justified) driving decisions.
3. **Reinforcement learning:** tabular/discretized approaches or function approximation, conditional on enough transitions and safe reset.

A learned predictive model is not synonymous with a neural-network policy; RL may itself use neural networks. The team may later combine approaches but should first compare independent strategies.

## Shared scientific contract — provisional
- Observation: time, population, usable/unavailable inventories by resource, work order state, completed vs planned infrastructure, recent production/consumption, possibly workforce capacity. Define exact fields and units after verification.
- Action: one feasible bounded production/investment command or wait. The environment validates actions and logs rejections.
- Episode: a defined disposable starting fortress and fixed simulated-time horizon; reset and RNG reproducibility still unverified.
- Common objective: shortage severity/duration, resource/investment costs, spoilage/excess holding, sustainable terminal inventory. Do not award points merely for building.
- Metrics: survival, food/drink service, dwarf-days of shortage, material/labor cost, spoilage, capacity utilization, wall-time/CPU, and error/invalid-action rate.
- Baselines: no-investment threshold policy; fixed-capacity expansion; adaptive/predictive investment policy.
- Comparison: separate training/tuning vs evaluation scenarios, comparable initial conditions, repeated runs, record hardware/commit/scenario/config and confidence intervals where practical.

The reward weights, step length, allowed actions, reset protocol and exact tick accounting are not finalized. Decide these jointly once a real production loop and bounded simulation are verified.

## Scope gate
First milestone: observe -> choose safe action -> execute legitimate production -> advance bounded ticks -> verify job completed -> observe actual inventory transition -> repeat from an approved experimental save.

Do not train an RL model or design a complex distributed runner before this end-to-end loop works.
