# Part B findings

Answer (a) to (f) in plain sentences. Every number below appears in outputs/ or is a simple difference or ratio of them, with the arithmetic shown.

## (a) The three bottleneck patterns

The three bottleneck patterns are Andheri | Evening (on_time_pct 8.2627, 472 orders), Koramangala | Evening (30.5785, 484 orders) and Whitefield | Lunch (51.4986, 367 orders). Together they hold 1323 orders (472 + 484 + 367), which is 15.15% of the 8734 clean orders (1323 / 8734). The fourth-lowest cell, Powai | Evening, is at 70.1717, which is 61.9090 points above Andheri | Evening (70.1717 - 8.2627), 39.5932 points above Koramangala | Evening (70.1717 - 30.5785) and 18.6731 points above Whitefield | Lunch (70.1717 - 51.4986), so the three cells stand clearly apart from the rest.

## (b) Lowest band, category and cluster

The lowest band is Evening (on_time_pct 54.2256), the lowest category is Fruits & Vegetables (62.8239) and the lowest cluster is Andheri (64.9351). A cluster average alone would have hidden the Whitefield lunch problem: Whitefield's cluster average is 76.5722, a middling value that looks acceptable, yet Whitefield | Lunch is 51.4986, which is 25.0736 points below it (76.5722 - 51.4986) and below even the lowest cluster average (Andheri, 64.9351). In the same way Koramangala's cluster average of 71.8623 hides an evening cell at 30.5785.

## (c) The boundary note

on_time_pct counts an order as on time at 10 minutes or less and is 77.9025, while on_time_pct_strict counts only orders under 10 minutes and is 65.0905, a gap of 12.8120 points (77.9025 - 65.0905). That gap is exactly the share of orders delivered at precisely 10 minutes, so "within 10 minutes" can be reported as either figure depending on whether 10 counts; it must be written down as one precise rule, either delivery_min <= 10 or delivery_min < 10, and used everywhere.

## (d) Test 1: bottleneck cells versus the rest

- H0: the mean delivery time of orders outside the three bottleneck cells is greater than or equal to the mean inside them.
- H1: the mean delivery time of orders outside the three bottleneck cells is lower than the mean inside them (the other orders are faster).
- alpha: 0.05
- p-value and decision: the mean outside is 8.1374 minutes and the mean inside is 12.0907 minutes, a difference of 3.9533 minutes (12.0907 - 8.1374); t = -52.8482 with 1676.2445 degrees of freedom and a one-tailed p-value printed as 0.0000 (below 0.00005), which is less than 0.05, so I reject H0.
- What a Type I error would mean in this business: it would mean concluding that these three cells are really slower when the gap is only chance, so riders and store capacity would be moved to cells that were not broken while the real problem stays unfixed.
- Why the p-value overstates the evidence: the three cells were picked because they looked worst out of 24, so the comparison is the worst-looking cells against the rest and not a fair coin-toss test, and the p-value does not account for that selection.

## (e) Test 2: Thane versus Powai (control comparison)

- H0 and H1: H0 is that the mean delivery time of Thane orders is greater than or equal to that of Powai orders; H1 is that Thane orders are faster on average (Thane mean lower than Powai mean); alpha is 0.05.
- p-value and decision: the Thane mean is 8.2602 minutes and the Powai mean is 8.3104 minutes; t = -0.6139 with 2882.7790 degrees of freedom and a one-tailed p-value of 0.2697, which is more than 0.05, so I fail to reject H0.
- Why failing to reject H0 is not proof that Thane and Powai are equal: it only means this sample does not show Thane to be faster; a small real difference could exist and be too small to detect with about 1449 Thane orders and 1437 Powai orders, and the test is one-tailed, so it says nothing about Powai being faster.
- What a Type II error would mean here: it would mean missing a real difference between the two clusters and treating them as equal while one of them is slower and left unfixed.

## (f) Where, but not why

A cell-level pattern shows where the promise breaks but not why, because it is a correlation between a place and a time of day and slow delivery and not proof that the cell causes the delay; one possible lurking variable is riders_per_open_order (rider supply), which may be thin in the evening cells and be the real reason those orders are slow.
