# Multi-Objective Bayesian Optimization for an Injectable Hydrogel (Simulated)

A small portfolio project applying multi-objective Bayesian optimization (MOBO) to a simulated formulation problem: tuning an injectable, thermoresponsive hydrogel for local drug delivery.

The experiments are emulated with physically motivated synthetic functions, not real lab data. The goal is to demonstrate the MOBO workflow, not to make claims about any real hydrogel system.

## Headline result

After 26 experiments, MOBO reached **95.8 ± 0.3%** of the maximum achievable hypervolume, compared with **86.0 ± 2.2%** for random search (mean ± std over 5 seeds). With 4× the budget (106 experiments), random search matched MOBO's 26-experiment result in only 1 of 5 seeds.

![MOBO vs random search](figures/benchmark_bo_vs_random.png)

## Problem setup

- **Design variables:** polymer concentration (15 to 30 wt%), crosslinker concentration (0 to 3 wt%)
- **Objectives (both maximized):** drug release duration (h), injectability score (0 to 100)
- **Tradeoff:** denser, more crosslinked gels hold the drug longer but are harder to inject
- **Method:** one Gaussian process per objective, with qLogNEHVI (noisy expected hypervolume improvement), built directly in BoTorch
- **Baseline:** random search from the same 6 initial formulations
- **Metric:** hypervolume of the true objectives of all formulations tested, relative to a reference point of (13 h, 15)

## Emulator

The two objectives are built from simple shapes chosen for physically plausible trends:

- **Release duration** increases with polymer concentration with diminishing returns, and has a crosslinker "sweet spot" that depends on the crosslinker-to-polymer ratio (too little crosslinker under-reinforces the network, too much makes it brittle). This ratio is an interaction between the two inputs.
- **Injectability** falls with polymer concentration, faster at high concentration, and falls steadily with crosslinker.
- Measurements include Gaussian noise (2 h for release, 3 points for injectability).

The resulting Pareto front has two branches in formulation space: no crosslinker at low polymer (high injectability) and crosslinker just below the sweet spot at higher polymer (long release). MOBO found both without being told.

![Formulations tested by MOBO](figures/mobo_pareto_front.png)


## Repository

| File | Contents |
|---|---|
| `01_single_objective.ipynb` | Warm-up: single-objective BO on the noisy Branin benchmark, plus experiments breaking the loop on purpose |
| `02_hydrogel_emulator.ipynb` | Design and checks of the emulator, and the true Pareto front |
| `emulator.py` | The emulator as an importable module |
| `sanity.py` | Environment check: prints the installed torch, gpytorch, and BoTorch versions |
| `03_mobo.ipynb` | One MOBO run, step by step, with plots of where it sampled |
| `04_benchmark.ipynb` | MOBO vs random search over 5 seeds, and the headline numbers |

## Limitations

- The emulator is synthetic. Parameter values give plausible trends but are not fitted to experimental data, and real formulations depend on more factors (temperature, drug type, salt content).
- The maximum hypervolume is estimated from 5000 random formulations, so percentages are slightly optimistic. This affects both methods equally.
- With the chosen reference point, MOBO under-explored the longest-release end of the front within 20 iterations; a lower injectability reference point or a larger budget would likely extend coverage there.
- Results are averaged over 5 seeds only.
- Random search results reproduce exactly from the seeds. BO results can differ slightly across machines (about ±0.1 to 0.2 percentage points) because of floating-point differences in GP fitting and acquisition optimization.

## Acknowledgments

This project was built with Claude (Anthropic) as a tutor and coding assistant. Claude helped scope the project and plan it in stages, explained the underlying concepts (Gaussian processes, acquisition functions, Pareto dominance, hypervolume), suggested the functional forms and parameter values for the emulator, and provided code templates with explanations, particularly for the later multi-objective and benchmarking sections. I made the design decisions (input ranges, direction of each effect, reference point), ran and checked every notebook, and investigated the results.

## Environment

- Python 3.11
- torch 2.15.0, gpytorch 1.15.2, botorch 0.18.1

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```
