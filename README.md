# Multi-Objective Bayesian Optimization for an Injectable Hydrogel (Simulated)

A small portfolio project applying multi-objective Bayesian optimization (MOBO) to a simulated formulation problem: tuning an injectable, thermoresponsive hydrogel for local drug delivery.

The experiments are emulated with physically-motivated synthetic functions, not real lab data. The goal is to demonstrate the MOBO workflow, not to make claims about any real hydrogel system.

## Status

Work in progress.

- [x] Environment setup
- [x] Single-objective BO warm-up
- [x] Synthetic hydrogel emulator
- [ ] Multi-objective BO loop (qLogNEHVI)
- [ ] Random search baseline and hypervolume comparison
- [ ] Results and plots

## Problem setup

- **Design variables:** polymer concentration (wt%), crosslinker concentration (wt%)
- **Objectives:** drug release duration (maximize), injectability (maximize)
- **Method:** Gaussian process surrogate with expected hypervolume improvement, built directly in BoTorch
- **Baseline:** random search with the same experiment budget

## Environment

- Python 3.11
- torch 2.15.0
- gpytorch 1.15.2
- botorch 0.18.1

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install botorch matplotlib jupyter
```