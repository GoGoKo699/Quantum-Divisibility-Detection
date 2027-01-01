# The snapshot experiment

## Calls and records

Each of m calls independently samples a sign vector X in {−1,+1}ⁿ from the same unknown distribution P and conjugates the input by Z on sites with negative signs. No sampled sign is supplied. A product of plus states followed by individual X-basis measurements recovers that sign vector exactly. Conversely, a simulator given m samples can apply the corresponding known gates inside any adaptive circuit, including circuits with reference systems. Thus the statistical experiments are equivalent at each m.

A null channel is any such endpoint of a continuous family of quantum channels from identity on the same n qubits, with a completely positive trace-preserving propagator between every earlier and later time. Intermediate channels need not be Pauli diagonal or time homogeneous. Repeated calls use the same endpoint with fresh randomness. The question concerns existence of an interpolation. It does not identify a particular physical history.

## A pure interaction

Take unknown means μᵢ in a fixed interval [a,b] with 0 < a < b < 1. Write σᵢ = √(1−μᵢ²). Under the product law P₀ of these signs, the centered variables have unit variance after division by σᵢ. For a k-set K, k ≥ 2, define

> `W_K(X) = − ∏_(i in K) (μᵢ−Xᵢ)/σᵢ,`  
> `P_K(X) = P₀(X) (1 + η W_K(X)).`

There are M = binom(n,k) possible locations. Different W functions have mean zero, variance one and zero cross moment under P₀, even on overlapping locations. A site belonging to just one of the sets gives a centered factor. Every marginal omitting any member of K agrees with the product law. In particular the means are unchanged. P₀ is a null, obtained by independent continuous Z flips of rates −log(μᵢ)/2 for unit time.

Take m → ∞, k = o(log m), M → ∞ and log M = m^o(1), meaning that log M grows slower than every fixed positive power of m. Write u = √(2 log M) and choose η = (u + c)/√m with c fixed. Then η is positive eventually and η times the maximum absolute score is o(1), since the latter is bounded by Cᵏ for a constant depending only on [a,b]. All tilted laws are valid for sufficiently large m. The [endpoint obstruction](obstruction.md) shows that none belongs to the null.

## The decision

For a test rejecting on event A, minimize over all quantum strategies

> `sup_(null P) P(A) + sup_(μ,K) P_K(Aᶜ),`

with event probabilities computed on m calls. The limit is Φ(−c), where Φ is the standard normal CDF. In particular the risk at c = 0 is one half. This is the sum of errors convention. Under equal priors a simple-versus-simple average error would instead divide the sum by two.

[Construction](scan.md) · [Lower bound](mixture.md)

[Reading order](README.md) · [Sources](../references/README.md) · [Checks](../verification/README.md)
