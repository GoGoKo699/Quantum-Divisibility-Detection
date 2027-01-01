# A scan protected against correlated nulls

## Test

Use the measured sign samples. For each K, compute all empirical moments on its subsets and the empirical singleton means vᵢ. Keep K only if each mean lies in [a/2,(1+b)/2] and every empirical moment differs from the product of the corresponding vᵢ by at most h = m^(−2/5). Define W_K(v) by replacing all means and standard deviations in the [score](model.md) with those from v. Reject if some retained set has

> √m · sample average of W\_K(v) \> u + u\^(−1/2).

The classical scan takes O(m M k 2ᵏ) arithmetic operations by direct enumeration. It uses O(mn + 2ᵏ + n) storage when retaining the samples and processing one set at a time. These are real-arithmetic bounds. Rounding the statistics with error o(1/u) at the final threshold does not change the limit. This search can be combinatorially expensive.

## A simultaneous event

Use τ = (1 + k + log M)/√m. By bounded-variable concentration, with probability tending to one uniformly over all sign laws, all empirical moments used differ from their expectations by at most τ. Indeed a union bound gives 2 M 2ᵏ exp(−m τ²/2). Here and below a fixed constant raised to O(k), and every fixed power of 1 + k + log M, is m^o(1).

For a retained set on this event its true means μ lie in a slightly enlarged compact subinterval of (0,1), and every true moment differs from the product of its means by at most 2h since (k+1)τ = o(h). Call sets meeting these latter deterministic conditions eligible. All their true moments are positive. Eligibility depends on the law, so the tail bound below uses no conditioning on observed data.

## Null bias

At a product vector p_S = ∏_(i in S) μᵢ the constant term of the log contrast vanishes. Taylor expansion gives, uniformly over eligible sets,

> 2ᵏ D\_K = Σ\_(S ⊆ K) (−1)\^\|S\| λ\_S / p\_S + O(Cᵏ h²)  
>         = − (∏\_(i in K) σᵢ/μᵢ) E W\_K(μ) + O(Cᵏ h²).

The additive constants in the linear term sum to zero. All occurrences of C denote bounds depending only on the fixed mean interval, and C may increase. The denominator p_S is at least a fixed positive constant to power k, justifying the uniform remainder. By the [endpoint inequality](obstruction.md), an eligible null has E W_K(μ) ≤ Cᵏ h². Its second moment differs from one by O(Cᵏ h), by expanding the squared score in sign monomials and using Xᵢ² = 1. Thus the centered variance is at most 1 + O(Cᵏ h).

## Fitting the means

For fixed signs the first two derivatives of the score in the means are bounded by Cᵏ on the chosen interval. At the true product law the expected first derivative vanishes in every coordinate because at least one other centered factor remains. For an eligible law each sample-averaged derivative evaluated at μ is therefore O(Cᵏ(h+τ)) on the simultaneous event, by the same expansion in empirical moments. Taylor expansion in v−μ bounds the difference of the two sample-averaged scores by Cᵏ(τ h + τ²), absorbing factors of k. Multiplying by √m makes both this error and the positive null bias o(1/u).

## Tails and power

For each deterministically eligible set, the centered true-mean score is bounded by 2Cᵏ. Bernstein's inequality bounds its standardized upper tail at t = u + u^(−1/2) − o(1/u) by

> exp(−t² / (2(1 + O(Cᵏ h) + 2Cᵏ t/(3√m)))).

The corrections to the exponent are o(1). Summing over M candidates gives a quantity tending to zero because t²/2 exceeds log M by a diverging amount. Add the single exceptional probability of the simultaneous event. This proves uniform vanishing worst false alarm even for a highly correlated null.

Under P_K the planted set passes the gate with probability tending to one, because the only local moment shift is at most η, with η + (k+1)τ = o(h). The true score has expectation η, variance 1 + o(1) and absolute value at most Cᵏ. The bounded triangular-array central limit theorem applies uniformly, for instance by the third absolute moment bound C^(3k)/√m. The fitted score differs by o(1) on the standardized scale. The probability that the planted statistic fails to exceed the threshold tends to Φ(−c). Scanning other sets can only decrease the miss probability.

[Matching lower bound](mixture.md)

[Reading order](README.md) · [Sources](../references/README.md) · [Checks](../verification/README.md)
