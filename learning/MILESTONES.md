# Thirty milestones

The first 10 steps build the tools for interpreting an endpoint as both a channel and a sign distribution. The remaining 20 connect them to the result. Each row builds on the indicated earlier steps. The [source bridge](README.md) identifies the background sections and translates their notation.

## Background

| ID | Central question | What to explain and why it matters | Builds on | Route |
|---|---|---|---|---|
| M01 | What is sampled on a call? | Identify a joint sign draw acting by conjugation. | — | [model](../science/model.md) |
| M02 | How can one read the signs? | Translate plus inputs and X measurements into a complete classical record. | M01 | [model](../science/model.md) |
| M03 | Could entangled probes reveal more? | Simulate the entire experiment from independently sampled signs. | M01, M02 | [model](../science/model.md) |
| M04 | What is a matrix unit? | Use off-diagonal entries to index the coherences a phase flip changes. | M01 | [Bridge](README.md) |
| M05 | What does a Schur channel multiply? | Connect the coherence kernel to a positive Gram matrix. | M04 | [Bridge](README.md) |
| M06 | How are sign moments indexed? | Match a subset to the difference of two basis strings. | M04, M05 | [obstruction](../science/obstruction.md) |
| M07 | What does continuous divisibility require? | Separate existence of propagators from a time-independent fit. | M01 | [model](../science/model.md) |
| M08 | Why center each sign? | Construct orthogonal product scores despite overlaps. | M02 | [model](../science/model.md) |
| M09 | What makes a pure interaction hidden? | Trace out one factor and recover the product margins. | M08 | [model](../science/model.md) |
| M10 | Which errors define the risk? | Combine worst false alarm and worst miss under distinct laws. | M03, M07, M09 | [model](../science/model.md) |

## Investigation

| ID | Central question | What to explain and why it matters | Builds on | Route |
|---|---|---|---|---|
| M11 | Which states cannot lose distinguishability? | Apply contractivity forward to the perfect final basis. | M07 | [obstruction](../science/obstruction.md) |
| M12 | Why can the intermediate basis move? | Count orthogonal supports before labeling pure outputs. | M05, M11 | [obstruction](../science/obstruction.md) |
| M13 | How do increments compose? | Multiply the magnitudes of consecutive Gram entries. | M12 | [obstruction](../science/obstruction.md) |
| M14 | Why square the magnitudes? | Use a Schur product to preserve positivity. | M13 | [obstruction](../science/obstruction.md) |
| M15 | Why take logarithms on a local cube? | Keep positive endpoint entries bounded away from zero along the path. | M14 | [obstruction](../science/obstruction.md) |
| M16 | What removes the constant matrix? | Use zero-sum vectors and a partition with vanishing remainder. | M15 | [obstruction](../science/obstruction.md) |
| M17 | Which direction tests a k-set? | Insert its parity character to obtain an alternating sum. | M06, M16 | [obstruction](../science/obstruction.md) |
| M18 | What fixes the sign? | Cancel singleton terms and retain the tilt of the full moment. | M09, M17 | [obstruction](../science/obstruction.md) |
| M19 | What can be checked exactly on finite cubes? | Compare explicit outcome probabilities with the signed contrast. | M18 | [Check](../verification/README.md) |
| M20 | Why restrict the scan? | Distinguish nearly product margins from distant correlated nulls. | M08, M18 | [scan](../science/scan.md) |
| M21 | What handles random screening? | Bound simultaneous deviations and enlarge to deterministic eligibility. | M20 | [scan](../science/scan.md) |
| M22 | How does the witness control bias? | Linearize the local logarithm and bound residual terms. | M18, M21 | [scan](../science/scan.md) |
| M23 | What protects against mean fitting? | Differentiate the score and find a remaining centered factor. | M08, M22 | [scan](../science/scan.md) |
| M24 | Why use an elevated threshold? | Apply Bernstein bounds uniformly over candidate locations. | M21, M22, M23 | [scan](../science/scan.md) |
| M25 | What controls misses? | Center the planted score and read the Gaussian shift. | M24 | [scan](../science/scan.md) |
| M26 | What is a least favorable experiment here? | Mix over possible locations at one fixed product null. | M03, M10 | [mixture](../science/mixture.md) |
| M27 | Why truncate the likelihood? | Remove rare high diagonal terms while retaining Gaussian mass. | M26 | [mixture](../science/mixture.md) |
| M28 | What happens for overlapping sets? | Tilt by both scores and recover a bivariate normal limit. | M08, M27 | [mixture](../science/mixture.md) |
| M29 | How can likelihood mass bound risk? | Concentrate a lower envelope under the null. | M27, M28 | [mixture](../science/mixture.md) |
| M30 | What does optimality certify? | Join the endpoint obstruction and sample bounds while keeping the alternative family explicit. | M19, M25, M29 | [mixture](../science/mixture.md) |
