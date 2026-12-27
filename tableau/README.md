# Tableau companion | Monthly demand and service

[View the published seasonal heatmap](https://public.tableau.com/app/profile/rebecca.scharf/viz/AmtrakDowneasterMonthlyRidershipandSeasonality20132026/Downeasterseasonality). The live Tableau view covers section 1. Sections 2 and 3 show how to recreate the service comparisons in Tableau.

[Download the monthly extract](Downeaster.csv) and connect it as a text file. The data has one row per calendar month. The [interactive web dashboard](https://rebeccascharf.github.io/amtrak-downeaster-ridership-reliability/) uses Plotly. These instructions reproduce the core comparisons in Tableau.

## Set up the data

- Set MonthStart to Date, RouteRides and Trains to whole numbers and TicketUSD to currency. Use calendar dates throughout.
- Format AnnualChange, EndpointOTP and CustomerOTP as percentages. Values are fractions. For example, 0.76 displays as 76%.
- Keep empty cells null. There are 166 route months, of which 34 include operating measures. Exclude missing observations from calculations. May 2020 is a reported zero.
- Keep the station and federal files separate. Joining a monthly total to each station would multiply the total.

## 1. Find the seasonal peaks

Place discrete YEAR(MonthStart) on Rows and discrete MONTH(MonthStart) on Columns. Set Marks to Square. Put SUM(RouteRides) on both Color and Label. Use a sequential blue palette anchored at zero, thousands separators, and calendar order. Allow contrast between labels and marks. Leave November and December 2026 blank. The July 2026 cell should read 63,374.

## 2. Compare the work season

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

## 3. Separate train and passenger punctuality

Use continuous monthly MonthStart from January 2024 to October 2026. Place Measure Values on Rows. Keep AVG(CustomerOTP) and AVG(EndpointOTP) and use Measure Names for color. Label both line ends and show the month in the tooltip. Keep the view at month level because the weights for aggregating the rates are unavailable. October 2026 should show 76% customer and 63% endpoint punctuality.

## Assemble and verify

Place the heatmap above the two service charts. Keep the April–July filter local to the service bars. Include the [source notes](../docs/METHODOLOGY.md) and label the data cutoff. Confirm that selecting a year preserves the intended comparison windows. Validate against [the SQL outputs](../analysis/) after every refresh.
