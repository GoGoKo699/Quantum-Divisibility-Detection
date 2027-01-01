# Why arbitrary intermediate controls cannot hide the sign

## What a continuous CP-divisible path must preserve

For a subset S write λ_S = E ∏_(i in S) Xᵢ, with λ_empty = 1. The snapshot fixes every computational basis projector, and multiplies the matrix unit between bit strings x,y by λ indexed by the places where x and y differ.

Select a k-set K and vary only the basis bits on K, fixing the others. Suppose λ_S > 0 for every S contained in K. A necessary condition for the null is

> D\_K = 2\^(−k) Σ\_(S ⊆ K) (−1)\^\|S\| log λ\_S ≥ 0.

To prove this, any two full basis projectors are perfectly distinguishable at the endpoint. Trace-distance contraction through the propagators forces their intermediate images to have orthogonal supports at all times. There are as many such images as dimensions, so each is a pure state and together they form a moving orthonormal basis. Use the entire basis in this dimension argument, then restrict to the selected strings.

In the consecutive bases a propagator fixes basis projectors. Every Kraus operator therefore maps each basis vector to a scalar times its corresponding output vector. The propagator acts entrywise on matrix units, by a correlation matrix C with unit diagonal, as follows directly by taking Gram products of the Kraus scalars. The corresponding absolute factors multiply along a partition.

## Taking logarithms without choosing branches

For each pair of selected strings, the magnitude of the matrix-unit multiplier from time zero is its trace norm after propagation. It is continuous, nonincreasing and bounded below by its positive endpoint value. Each partition increment has magnitude given by a ratio of these norms. Thus the maximum deviation of their squared magnitudes from one vanishes with mesh size.

The entrywise squared magnitude matrix B of C is positive semidefinite by the Schur product theorem. For any real vector h of zero sum, its quadratic form on B minus the all-ones matrix is nonnegative. Entrywise log B differs from B minus the all-ones matrix by at most a constant times the squared deviation, once increments are close to one. For each entry the sum of first-order deviations is bounded by the negative logarithm of the product, which is finite. Summed remainders tend to zero. The dimension is fixed during this argument. The entrywise log of the final absolute multiplier matrix consequently has nonnegative quadratic form on every such h, after dividing by two.

Choose h_x = (−1) raised to the Hamming weight of x on K. Each difference mask S occurs 2ᵏ times and gives the sign (−1)^|S|. Rescaling yields D_K ≥ 0. Neither an inverse endpoint outside this subspace nor a global logarithm of the superoperator was used.

## Apply the witness

On P_K the moments over proper subsets are products of means. At K the product is changed by (−1)^(k+1) η ∏ σᵢ. All are positive eventually. The alternating sum cancels the product contribution for k ≥ 2, giving

> D\_K = (−1)\^k 2\^(−k) log(1 + (−1)\^(k+1) η ∏\_(i in K) σᵢ/μᵢ) \< 0.

Here the product is of the ratios. This sign rules out the entire null. For the upper bound on risk we need only necessity, locally on candidate sets whose moments are positive.

[Finite example](../learning/README.md) · [Statistical use](scan.md)

[Reading order](README.md) · [Sources](../references/README.md) · [Checks](../verification/README.md)
