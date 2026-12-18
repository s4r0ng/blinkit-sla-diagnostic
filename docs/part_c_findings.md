# Part C findings: recommendation for the regional operations director

Numbers come from outputs/part_c_results.txt and outputs/part_c_regression.csv (or are a simple ratio or difference, arithmetic shown).

## (a) The three fixes in priority order

Estimated minutes saved over the four weeks, from the final model (items, distance_km, evening_peak, fruits_veg; n = 8734, R-squared 0.6790):

| Pure minutes-saved rank | Fix | Estimated minutes saved | Per affected order (minutes / orders) | Pattern or category it addresses |
|---|---|---|---|---|
| 1 | shorter_radius_0_5km | 9028.5037 | 9028.5037 / 8734 = 1.0337 | distance_km, which affects every order |
| 2 | evening_peak_capacity | 7017.7456 | 7017.7456 / 2757 = 2.5454 | the evening band (on_time_pct 54.2256) and the bottleneck cells Andheri \| Evening (8.2627) and Koramangala \| Evening (30.5785) |
| 3 | fruits_veg_picking | 2960.5123 | 2960.5123 / 1891 = 1.5656 | the Fruits & Vegetables category (on_time_pct 62.8239) |

Recommended priority (this is judgement, not a finding): 1. evening_peak_capacity, 2. fruits_veg_picking, 3. shorter_radius_0_5km. This differs from the pure ranking, where shorter_radius_0_5km is first, for three reasons. First, two of the three bottleneck patterns from Part B are evening cells, and the evening fix saves 2.5454 minutes on each affected order, against 1.0337 minutes per order for the radius change. Second, the radius fix needs a change to the store network, which cannot be done as quickly as adding evening riders or changing a picking process, and the model does not say that a 0.5 km cut in the average distance is achievable. Third, fruits_veg_picking saves the fewest minutes in total but targets the lowest category, at the smallest change to the network. One limit to keep in mind: the evening fix alone does not bring the worst cell to the promise, because Andheri | Evening has a mean delivery time of 13.6377 minutes and 13.6377 - 2.5454 = 11.0923 minutes is still above 10.

## (b) Full model versus final model

In the full model the coefficient on riders_per_open_order is +0.2662, which says that more riders per open order goes with slower delivery; that makes no business sense. The reason is multicollinearity: corr_riders_evening_peak is -0.9607, and an absolute value above 0.70 means the two predictors carry nearly the same information (riders per open order falls in the evening peak). The model cannot separate their effects, so the sign and size of both coefficients are unreliable; the evening_peak coefficient moves from 2.7852 in the full model to 2.5454 in the final model, a change of 0.2398 (2.7852 - 2.5454). Dropping riders_per_open_order is reasonable because R-squared barely changes (0.6792 to 0.6790, a drop of 0.0002), because it is a ratio that follows demand rather than a lever operations set directly, and because it leaves a coefficient on evening_peak that can be used to size a fix. Dropping it does not mean riders do not matter: the evening_peak coefficient now also carries the effect of thinner rider cover in the evening, which is why adding evening capacity is the plausible fix (judgement).

## (c) The flagged cluster

Andheri is the one flagged cluster: its mean residual is 0.9345 minutes (top_residual_cluster_mean), above the 0.5 threshold by 0.4345 (0.9345 - 0.5). On average an Andheri order takes 0.9345 minutes longer than the model predicts from items, distance, evening peak and fruits and vegetables, so something specific to Andheri is missing from the model (a lurking variable, for example store capacity or local road conditions, which the data does not contain). The next cluster, Koramangala, is at 0.3145 and is not flagged, while Powai (-0.4657), HSR Layout (-0.4916) and Thane (-0.4986) are over-predicted. This fits Part B, where Andheri is the lowest cluster (64.9351) and Andheri | Evening is the worst cell (8.2627). The limit of the model is that the fixes sized above are averages across all clusters and will probably not fully repair Andheri; Andheri needs a local investigation before more is spent there.

## (d) How to test the first fix as a randomised A/B experiment

- What is randomised, and the unit of randomisation: the unit is the store-evening shift (one dark store on one evening, 19:00 to 22:59), randomly assigned to get the extra rider capacity or not, within each cluster so that all six clusters appear in both groups; orders are not randomised one by one because the riders of a shift serve all of its orders.
- Control group and test group: the control shifts run the normal rider roster; the test shifts run with the added evening rider capacity.
- Metric: the on-time rate of the evening orders of each shift (share delivered in 10 minutes or less, the same rule as on_time), with on_time_pct_strict, median_delivery_min and the blank share as guardrails.
- H0 and H1: H0 is that the mean on-time rate of test shifts is less than or equal to that of control shifts; H1 is that the mean on-time rate of test shifts is higher.
- alpha: 0.05, with the number of shifts and the duration fixed before the test starts.
- One caveat that follows from correlation not being causation: the 2.5454 minutes per evening order comes from observational data, where the evening peak is bundled with other things (fewer riders per open order, different customers, traffic), so adding riders may remove only part of that time; the experiment measures the real effect, and the model estimate should not be promised as a result.
