# Executive memo

To: Regional Operations Director. From: Sarang Mahajan, Operations Analytics. Date: 19 December 2026.

## Problem

Our 10-minute promise holds for 77.9025% of 8734 clean orders over 28 days in Mumbai and Bengaluru. The decision is which three fixes operations make first: riders and store time spent in the wrong places leave the worst cells broken.

## Challenge

The extract needed cleaning first: 60 duplicate rows, 266 orders with no delivery time and 23 impossible times. The promise breaks in three cells: Andheri | Evening at 8.2627% on time, Koramangala | Evening at 30.5785% and Whitefield | Lunch at 51.4986%. Those cells average 12.0907 minutes against 8.1374 elsewhere, but they were picked because they looked worst, so the test overstates the evidence. The model shows association only: cause unknown.

## Resolution

Make three fixes in this order:

1. Add evening rider capacity: an estimated 7017.7456 minutes saved over four weeks, 2.5454 minutes per evening order.
2. Fix fruits and vegetables picking: an estimated 2960.5123 minutes.
3. Cut average delivery distance by 0.5 km: the largest estimate, 9028.5037 minutes, but it needs network changes, so it comes third.

Costs are not in this data; Finance should price each fix in INR before approval.

Caveat: Andheri orders run 0.9345 minutes slower than the model explains, cause unknown, so these fixes may not repair Andheri.

Next step: the City Operations Head runs a four-week A/B test of extra evening riders on randomly chosen store evenings, starting 4 January 2027.
