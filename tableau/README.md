# Amtrak Downeaster | Tableau Public

[**Operations overview**](https://public.tableau.com/app/profile/rebecca.scharf/viz/AmtrakDowneasterMonthlyRidershipandSeasonality20132026/Operationsoverview) · [**Downeaster seasonality**](https://public.tableau.com/app/profile/rebecca.scharf/viz/AmtrakDowneasterMonthlyRidershipandSeasonality20132026/Downeasterseasonality) · [**2025 disruptions**](https://public.tableau.com/views/AmtrakDowneasterMonthlyRidershipandSeasonality20132026/2025disruptions) · [**Maine stations**](https://public.tableau.com/views/AmtrakDowneasterMonthlyRidershipandSeasonality20132026/Mainestations)

[Monthly data](Downeaster.csv) · [Source notes](../docs/METHODOLOGY.md)

[![Four linked Tableau charts show monthly rides, trains operated, rides per train and passenger punctuality for 2024–26.](operations_overview.jpg)](https://public.tableau.com/app/profile/rebecca.scharf/viz/AmtrakDowneasterMonthlyRidershipandSeasonality20132026/Operationsoverview)

## What changed in June?

Hover over June 2025 in **Trains operated** to highlight June in all four charts. Compare the orange line with the blue and green lines.

| June | Route rides | Trains operated | Board rides per train | Customer on-time performance |
|---|---:|---:|---:|---:|
| 2024 | 50,853 | 298 | 170.65 | 70% |
| 2025 | 43,033 | 240 | 179.30 | 61% |
| 2026 | 50,312 | 298 | 168.58 | 80% |

With 58 fewer trains during the 2025 work period, June ridership fell 15.4% year over year while rides per train rose 5.1%. Planners would need seat counts and departure-level sellouts to assess crowding. The monthly figures alone cannot isolate the effect of track work.

Use **Seasonality 2013–26** to see whether a summer peak is unusual. The historical view spans January 2013 through October 2026. The overview compares 34 months of operating data. The headline comparisons use January–October each year.

## Which month warrants a closer look?

[![Monthly changes in rides, trains, rides per operated train and customer punctuality](service_disruptions.jpg)](https://public.tableau.com/views/AmtrakDowneasterMonthlyRidershipandSeasonality20132026/2025disruptions)

Across April–July 2025, the route ran 142 fewer trains, recorded 30,903 fewer rides and earned $942,723 less in nominal ticket revenue than in the same months of 2024. **May** had the largest ride decrease. **June** had the largest service decrease, yet an average of 8.66 more rides per train. Check train-level sellouts and usable seats during future work windows.

The [event log](../data/service_events.csv) records the April 1 start, April 28 equipment report and July 29 completion. The analysis uses full months, including days without changes. Equipment and route work overlapped. These differences cannot measure the effect of either event in isolation.

## Which stations should planners study first?

[![Maine station map paired with descending activity bars for Amtrak FY2025](maine_stations.jpg)](https://public.tableau.com/views/AmtrakDowneasterMonthlyRidershipandSeasonality20132026/Mainestations)

Hover over **Wells** to locate WEM on the map and see 63,093 boardings and alightings. The two busiest stations, Portland and Brunswick, accounted for 60.3% of Maine activity. Annual counts can guide where to study staffing. Shift decisions need hourly demand, service calendars and queue data.

## Recreate the four tabs

Connect [Downeaster.csv](Downeaster.csv) as a text file. The separate [web dashboard](https://rebeccascharf.github.io/amtrak-downeaster-ridership-reliability/) includes the disruption analysis and additional comparisons.

## Set up the data

- Set MonthStart to Date, RouteRides and Trains to whole numbers and TicketUSD to currency. Use calendar dates throughout.
- Format AnnualChange, EndpointOTP and CustomerOTP as percentages. Values are fractions. For example, 0.76 displays as 76%.
- Keep empty cells null. There are 166 route months, of which 34 include operating measures. Exclude missing observations from calculations. May 2020 is a reported zero.
- Keep the station and federal files separate. Joining a monthly total to each station would multiply the total.

### Operations overview

Filter the four line sheets to 2024–26. Put discrete calendar month on Columns and year on Color. Use the same year colors across sheets. Put one measure on Rows in each sheet, using SUM(RouteRides), SUM(Trains), AVG(RidesPerTrain) and AVG(CustomerOTP). Each year-month represents a single record. Format CustomerOTP as a percentage. For multi-month rides per train, use the weighted calculation below.

Arrange the four sheets in a two-by-two grid. Add a highlight action on hover from all four sheets to all four sheets using calendar month only. Check that hovering over June highlights June in every year. Keep the headline values fixed to the same ten months in each year. Add navigation to the historical sheet and publish with tabs visible.

### Downeaster seasonality

Place discrete YEAR(MonthStart) on Rows and discrete MONTH(MonthStart) on Columns. Set Marks to Square. Put SUM(RouteRides) on both Color and Label. Use a sequential blue palette anchored at zero, thousands separators, and calendar order. Allow contrast between labels and marks. Leave November and December 2026 blank. The July 2026 cell should read 63,374.

### 2025 disruptions

Connect [TrackWork.csv](TrackWork.csv) as an independent source. Place Month on Rows and the four change measures on Columns in the order shown. Fit the entire view and label the bars. Each value subtracts the same month in 2024 from 2025. A change from 70% to 61% is −9 percentage points. Calculate the four-month rides-per-train change from the two ratios of sums. The difference of unrounded monthly ratios can differ by 0.01 from subtracting displayed values.

### Maine stations

Connect [MaineStations.csv](MaineStations.csv) separately. Use average latitude and longitude, put Code on Label and Station on Detail, then size circles by Activity. Put Station and Code on Rows for the second sheet, sort by descending activity and label the bars. Set a hover highlight between the two sheets on Code. Coordinates are approximate. Each row represents one Maine stop during October 2024–September 2025. No route-month or federal performance rows are joined.

### Refresh and verify

From the repository root, run `python tableau/build_views.py` after refreshing the monthly extract. Run `python -m unittest discover -s tests -v` to check the published CSVs against the source data. Refresh the three connections in Tableau, review both phone and desktop layouts and republish after updating the written figures.

## Optional checks outside the published workbook

### Compare the work season

Filter MonthStart to 2024–26, then months April through July. Place discrete YEAR(MonthStart) on Columns and SUM(Trains) on Rows. Use bars starting at zero, with an annotation on the 2025 mark. Add the following field to Tooltip.

```tableau
// Rides per operated train
IF SUM([Trains]) > 0 THEN SUM([BoardRides]) / SUM([Trains]) END
```

| April–July | Trains operated | Board rides per train |
|---|---:|---:|
| 2024 | 1,210 | 168.67 |
| 2025 | 1,068 | 162.16 |
| 2026 | 1,211 | 171.98 |

Use the ratio of sums to weight by the number of operated trains. Keep the monthly historical RouteRides series out of this calculation because the two vintages differ by 80 rides in May and June 2026 combined. Do not interpret this ratio as the percentage of seats filled.

### Separate train and passenger punctuality

Use continuous monthly MonthStart from January 2024 to October 2026. Place Measure Values on Rows. Keep AVG(CustomerOTP) and AVG(EndpointOTP) and use Measure Names for color. Label both line ends and show the month in the tooltip. Keep the view at month level because the weights for aggregating the rates are unavailable. October 2026 should show 76% customer and 63% endpoint punctuality.

After each refresh, compare the displayed values with the [SQL outputs](../analysis/) and update the headline, annotations and source cutoff.
