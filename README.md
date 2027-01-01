# Detecting a hidden violation of quantum divisibility

**How many uses of one channel snapshot detect a hidden many-body violation of continuous CP divisibility?**

The device applies a random string of Z flips on each independent use. A perturbation on k unknown sites leaves every smaller marginal exactly as it was. The question is whether that single channel could end a continuous evolution with completely positive propagators. Even the intermediate bases may change.

Let M be the number of candidate k-site sets and η the strength of the [standardized interaction](science/model.md). If √m η = √(2 log M) + c for m uses, then

> `optimal worst false alarm + worst miss → Φ(−c).`

Here Φ is the standard normal distribution function. The result holds for k ≥ 2 with k = o(log m), M growing and log M subpolynomial in m, with unknown product means in a fixed compact subinterval of (0,1). A product-state experiment attains the bound. Its classical search over candidate sets can be expensive.

The null includes correlated, continuously CP-divisible phase-flip endpoints. The alternatives have one specified type of signed perturbation. A pass of the test does not certify a general channel or its microscopic history.

## Follow the argument

1. [The snapshot experiment](science/model.md) — Define the channel, the hard family and the minimax risk.

2. [Why arbitrary intermediate controls cannot hide the sign](science/obstruction.md) — Turn an endpoint constraint into a witness on any selected sites.

3. [A scan protected against correlated nulls](science/scan.md) — Estimate the local means, restrict to near-product margins and calibrate the false-alarm probability.

4. [Why a joint quantum test cannot improve the window](science/mixture.md) — Recover the full Gaussian risk from a truncated mixture even when the candidate sets overlap.

[Scientific guide](science/README.md) · [Prior work and bibliography](references/README.md) · [Educational bridge](learning/README.md) · [30 milestones](learning/MILESTONES.md) · [Reader guide](llms.txt)

## Reproduce the examples

Run `python3 verification/check.py` from the repository root. The [verification guide](verification/README.md) explains the finite checks and their limits.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
