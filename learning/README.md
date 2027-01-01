# From the source to the result

Use [John Watrous, The Theory of Quantum Information (2018)](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), §§2.2 and 4.1.3. A correlation matrix acts by multiplying each matrix entry. If the input and output bases differ, label basis vectors by their input indices and use a different basis at the output. A Kraus operator that sends each basis projector to its own pure output direction has one scalar per index. Inner products of these scalar lists give the correlation matrix.

## Two sites

Take singleton means 3/5. Independence gives pair moment 9/25. Reducing it to 8/25 keeps all four probabilities nonnegative, by the formula (1 + 3x/5 + 3y/5 + 8xy/25)/4. The interaction has strength 1/16 since the product of the two standard deviations is 16/25. The log contrast is log(8/9)/4, strictly negative. A product fit based only on the two singletons misses it entirely.

The [endpoint proof](../science/obstruction.md) turns this sign into an obstruction even along changing bases. The [scan](../science/scan.md) asks how large the sign must be to survive searching many possible subsets. The standardized interaction, rather than the raw moment shift, sets that statistical scale.

[Thirty milestones](MILESTONES.md) · [Detailed proofs](../science/README.md) · [Reference list](../references/README.md)
