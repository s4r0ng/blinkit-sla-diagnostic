# Part B findings

Answer (a) to (f) in plain sentences. Quote only numbers that appear in outputs/ (or a simple ratio or difference of them, with the arithmetic shown). Money, if any, is written INR 400 or 400 Rupees.

## (a) The three bottleneck patterns

TODO: name the three cells with their on_time_pct, and say how far the fourth-lowest cell is from them (difference, arithmetic shown).

## (b) Lowest band, category and cluster

TODO: give the lowest band, category and cluster with their on_time_pct. Then say why a cluster-level average alone would have hidden a pattern (use a specific example from your own tables).

## (c) The boundary note

TODO: compare on_time_pct (delivery_min <= 10) with on_time_pct_strict (delivery_min < 10). Say why "within 10 minutes" must be written down as one precise rule.

## (d) Test 1: bottleneck cells versus the rest

- H0: TODO
- H1: TODO
- alpha: 0.05
- p-value and decision: TODO
- What a Type I error would mean in this business: TODO
- Why the p-value overstates the evidence (the three cells were picked because they looked worst): TODO

## (e) Test 2: Thane versus Powai (control comparison)

- H0 and H1: TODO
- p-value and decision: TODO
- Why failing to reject H0 is not proof that Thane and Powai are equal: TODO
- What a Type II error would mean here: TODO

## (f) Where, but not why

TODO: one sentence on why a cell-level pattern shows where the promise breaks but not why (correlation, not causation), and name one possible lurking variable.
