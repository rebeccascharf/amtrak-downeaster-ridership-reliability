# Methods and source register

## Scope and definitions

This release freezes calendar ridership at October 2026. [NNEPRA’s route history](https://www.nnepra.com/wp-content/uploads/2026/12/MASTER-Ridership-Chart-NNEPRA.com_.pdf) supplies 13 complete years and ten months of 2026. May 2020 is a published zero. November and December 2026 are absent. Trend analysis counts rides, including repeat trips. A month’s route volume does not count unique people.

The agency’s board fiscal year starts in July. Its budget, nominal ticket revenue, passenger miles, train counts and two punctuality measures use the monthly board actuals. Endpoint on-time performance (OTP) refers to trains at the endpoint. Customer OTP refers to passengers at their destinations. Monthly percentages stay separate because counts of eligible trains and passengers for weighting each measure are unavailable.

[Amtrak’s FY2025 Maine report](https://www.amtrak.com/content/dam/projects/dotcom/english/public/documents/corporate/statefactsheets/MAINE25.pdf) counts 414,734 Maine station boardings and alightings. A rider can create multiple station events. Portland recorded 167,342 (40.3%). The separate FY2025 route figures of 549,121 rides and 78.4% customer OTP are fiscal reference values.

The [FRA FY2026 Q3 report](https://railroads.fra.dot.gov/sites/fra.dot.gov/files/2026-10/FY26%20Q3%20Performance%20and%20Service%20Quality%20Report_PDFa.pdf) measures customer arrivals within 15 minutes of the scheduled arrival at the detraining station. The five federal quarters start in April 2025 and end in June 2026. The final quarter recorded 92%. The federal fiscal year begins in October. This series is displayed independently.

## Board packet selection

Transcribed the ridership, ticket revenue and performance tables for each block below. The URL in each row identifies the vintage. Reports overlap and occasionally revise earlier figures. Values are never averaged across packets.

| Calendar rows | Packet and selection notes |
|---|---|
| Jan–Jun 2024 | [Jan 9, 2025](https://www.nnepra.com/wp-content/uploads/2025/01/2025-0109-Board-Packet-Final-v2.pdf), FY24 rows |
| Jul 2024–Mar 2025 | [Jun 2, 2025](https://www.nnepra.com/wp-content/uploads/2025/06/2025-0602-Board-Packet-FINAL.pdf), revised FY25 figures including 308 trains in July 2024 |
| Apr–Jun 2025 | [Nov 17, 2025](https://www.nnepra.com/wp-content/uploads/2025/11/2025-1117-Board-Packet-FINAL.pdf), completed FY25 figures |
| Jul–Sep 2025 | [Feb 23, 2026](https://www.nnepra.com/wp-content/uploads/2026/02/2026-0223-Board-Packet-FINAL.pdf), including revised July 2025 train count of 306 vs 304 in the earlier report |
| Oct 2025–Oct 2026 | [Nov 23, 2026](https://www.nnepra.com/wp-content/uploads/2026/12/2026-1123-Board-Packet-FINAL.pdf), printed pages 4–5, PDF pages 7–8 |

### Exceptions and checks

1. **May 2025 label.** The November 2025 performance table prints “May 24” on the FY25 line between April and June 2025. The ridership table identifies May 2025. We assign 258 trains, 3,004,451 passenger miles and 64% endpoint / 77% customer OTP to May 2025 based on row order, fiscal year and reconciliation to the annual controls. The independent May 2024 row reports 310 trains. For a check excluding May entirely, April, June and July recorded 810 trains in 2025 and 904 in 2026.
2. **Route vs board.** May 2026 history reports 46,036 vs 46,030 board rides and June reports 50,312 vs 50,238. The four-month absolute gain is 35,153 in history and 35,073 in board actuals. See [the reconciliation](../analysis/source_differences.csv).
3. **FY25.** The operating rows sum to the board’s 552,649 rides, 3,457 trains, 48,270,709 passenger miles and $12,992,599 in ticket revenue.
4. **FY26.** The monthly rows sum to 568,310 rides and 3,576 trains, matching board controls. Monthly passenger miles total 49,128,266 vs the printed 44,717,975. The difference of 4,410,291 equals the June 2026 row. This does not establish the cause. Monthly revenue totals $13,678,617 vs $13,652,971 printed, a $25,646 difference. Preserve both comparisons and exclude these annual totals from recommendations. Monthly revenue per train is indicative and uses the published monthly figures.
5. **Geography.** [Operator station directory](https://amtrakdowneaster.com/stations/) for order, names and states. Coordinate references by station are linked in [the stops file](../data/corridor_stops.csv). The map projects rounded latitude/longitude using a local equirectangular approximation. Connections show service order, with no inference about precise alignment, mileage or service on a specific date.

## Service events and attribution

The [NNEPRA announcement](https://www.nnepra.com/major-railroad-tie-replacement-project-begins-next-week/) and [operator advisory](https://amtrakdowneaster.com/experiences/planningpro/) describe work beginning April 1, 2025, including intermittent changes to some midday trains and bus substitutions. The [October board packet](https://www.nnepra.com/wp-content/uploads/2025/10/2025-1009-Board-Packet-Final.pdf) reports July 29 completion. The April 28 minutes in the June 2 packet also document reduced trainset seating after Horizon equipment was grounded. The report date does not define the entire exposure period.

Compare whole months April–July within each year. Work was intermittent, and the July window includes two days after completion. January–March and August–October provide a comparison with the work months excluded. No untreated comparison route or train-level counterfactual is available. Service changes, seats, scheduling, events, fares and weather may all matter. Do not infer lost rides, missed revenue, causation, seat occupancy or individual cancellations.

| History window | 2024 | 2025 | 2026 | Change vs 2025 |
|---|---:|---:|---:|---:|
| Jan–Oct | 494,281 | 453,308 | 499,237 | +45,929 |
| Apr–Jul | 204,095 | 173,192 | 208,345 | +35,153 |
| Apr–Jun only | 146,241 | 118,118 | 144,971 | +26,853 |
| Jan–Mar plus Aug–Oct | 290,186 | 280,116 | 290,892 | +10,776 |

Divide the window gain by 45,929 to measure contribution to the net increase. The 76.5% share is timing, not an estimate of the share caused by work. In board data, the ratio of total rides equals the ratio of trains times the ratio of rides per train. Compute from sums, before rounding. Changes of 13.4% and 6.1% compound to 20.3%. A passenger can travel only part of a route, so even the busiest month does not measure peak loads.

## Seasonal benchmarks

Each historical target uses the same month one year earlier or the arithmetic mean of that month one and two years earlier. Both predictors are known one or two months before the target. Each target is scored once. No fitting or future observations enter the predictors. This is a retrospective comparison using the released history, not archived real-time data vintages. It is descriptive model comparison without a separate post-selection test set.

For January 2024–October 2026 (34 targets), MAE is 4,668.35 and 4,475.60 rides respectively. WAPE is 9.737% and 9.335%. MAE averages absolute errors. WAPE divides their sum by total observed rides. Extending scoring to 2023 includes comparisons to a very low 2021 baseline and reverses the ranking. [See all windows](../analysis/model_scores.csv). The two November and December benchmarks use only information through October 2026. They are scenarios, not actuals, prediction intervals or a staffing forecast.
