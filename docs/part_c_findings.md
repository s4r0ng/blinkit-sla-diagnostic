# Part C findings: recommendation for the regional operations director

Numbers come from outputs/part_c_results.txt and outputs/part_c_regression.csv (or are a simple ratio or difference, arithmetic shown).

## (a) The three fixes in priority order

TODO: list the three fixes in the order you recommend, each with its estimated minutes saved and the bottleneck pattern or category from Part B it addresses. If your recommended priority differs from the pure minutes-saved ranking, say where and why. Label any judgement as judgement, not as a finding.

## (b) Full model versus final model

TODO: say what the wrong-looking coefficient on riders_per_open_order in the full model tells you (use corr_riders_evening_peak) and why dropping that predictor is reasonable.

## (c) The flagged cluster

TODO: name the flagged cluster, if any, and say what its mean residual tells you about the limits of the model (something specific to that cluster is missing). If none is flagged, say so and what that means.

## (d) How to test the first fix as a randomised A/B experiment

- What is randomised, and the unit of randomisation: TODO
- Control group and test group: TODO
- Metric: TODO
- H0 and H1: TODO
- alpha: TODO
- One caveat that follows from correlation not being causation: TODO
