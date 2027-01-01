# Why a joint quantum test cannot improve the window

## Compare with one product law

Fix the means strictly inside the allowed interval and mix the M planted locations uniformly. By the [sample simulation](model.md), it suffices to lower bound the classical sum of errors between this mixture and its product null. Set

> `Z_K = m^(−1/2) Σ_t W_K(X_t),`  
> `L_K = ∏_t (1 + η W_K(X_t)),      L = M^(−1) Σ_K L_K.`

The optimum simple sum of errors is E₀ min(1,L). Put s = u − u^(−1/2). Replace each L_K by zero unless Z_K ≤ s and the sample mean of W_K² lies within m^(−1/4) of one. Denote the resulting averaged likelihood by B. It is nonnegative and B ≤ L.

## First and diagonal moments

Under the planted law, W_K has mean η and second moment 1 + O(η Cᵏ). Its empirical second moment satisfies the cutoff with probability tending to one by the fourth moment bound. The central limit theorem therefore gives E₀ B → r = Φ(−c).

On the retained event, with v = √m η = u+c, Taylor's formula gives

> `log L_K ≤ v s − v²/2 + o(1)`  
> `        = log M − √u − c²/2 − c/√u + o(1).`

The square cutoff costs at most v² m^(−1/4)/2, and the cubic remainder is bounded by O(m η³ C^(3k)), both vanishing. Hence the diagonal terms in E₀ B² total o(1), by bounding one likelihood factor by o(M) and using expectation one for the other.

## Overlaps of locations

For distinct J and K the product L_J L_K has expectation exactly one, by the single-sample orthogonality of their scores. It thus defines a new iid tilted experiment. In that experiment each score has mean η + O(η² C^(3k)), variance 1 + O(η C^(4k)) and their covariance is O(η C^(4k)). These follow by expanding the two factors of the tilt and using the zero cross moment. The mean remainder times √m vanishes. Each square cutoff passes with probability tending to one. The bivariate central limit theorem for the two centered sums gives independent standard normals in the limit, uniformly over distinct pairs. One can take any sequence of pairs and apply the scalar bounded triangular-array theorem to every fixed linear combination. All moment bounds are uniform even when k−1 sites are shared.

Consequently each off-diagonal truncated product has expectation r² + o(1). This proves B → r in mean square. The simple sum of errors is at least E₀ min(1,B) → r. Together with the [product-probe scan](scan.md) this proves the asserted minimax limit. The truncation is material. An unrestricted diagonal second moment can grow well before a reliable test becomes possible.

[Reading order](README.md) · [Sources](../references/README.md) · [Checks](../verification/README.md)
