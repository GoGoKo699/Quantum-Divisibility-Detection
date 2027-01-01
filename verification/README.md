# Reproducing the examples

Use Python 3.10 or later with the standard library. Keep assertions enabled. From the repository root run

> `python3 verification/check.py`

For six sites the script enumerates 64 outcomes for each interaction order from two through five. It checks normalization, all proper local moments, every same-order score expectation and the equality of the alternating log contrast with its analytic expression, to absolute tolerance 10⁻¹³. Expect four negative witnesses and the message “All margins and likelihood scores agree.” This does not test arbitrary continuous paths or large-sample Gaussian limits.

[Scientific arguments](../science/README.md) · [Source](check.py)
