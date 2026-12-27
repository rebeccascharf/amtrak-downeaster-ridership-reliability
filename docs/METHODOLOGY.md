# Definitions, validation, limitations and sourcing

## Temporal boundaries and units

- Primary monthly route data: **calendar months** January 2024 to October 2026, one observation per year-month, ridership counts in passengers/rides as published. Do not zero-fill or forecast November–December 2026.
- NNEPRA November 2026 operating packet: different source, **NNEPRA fiscal years July–June** (July 2026 labeled FY27). Its actual/budget ridership figures must be compared within that source.
- FRA FY2026 Q3: **April–June 2026**, with federal fiscal-year quarters October–September. The report defines customer OTP as passengers arriving within 15 minutes of scheduled arrival at their detraining stations.
- Amtrak FY2025 Maine factsheet: fiscal-year Maine **station ons+offs** counts (sum across six Maine stations 414,734), plus distinct FY2025 total route ridership 549,121 and FY2025 customer OTP 78.4%.
- NNEPRA endpoint OTP: board-reported endpoint train on-time percent. Its customer OTP counts passengers' experience; never substitute one for the other. NNEPRA's monthly customer OTP and FRA's quarterly customer OTP are presented independently.

## Provenance

NNEPRA monthly history: https://www.nnepra.com/wp-content/uploads/2026/12/MASTER-Ridership-Chart-NNEPRA.com_.pdf
NNEPRA Nov board packet (printed pages 4–5, PDF pages 7–8, ridership and on-time performance): https://www.nnepra.com/wp-content/uploads/2026/12/2026-1123-Board-Packet-FINAL.pdf
Amtrak Maine FY2025 factsheet (pages 1–3): https://www.amtrak.com/content/dam/projects/dotcom/english/public/documents/corporate/statefactsheets/MAINE25.pdf
FRA FY2026 Q3 report (pages 9–10 and 28): https://railroads.fra.dot.gov/sites/fra.dot.gov/files/2026-10/FY26%20Q3%20Performance%20and%20Service%20Quality%20Report_PDFa.pdf

## Reconciliation and quality assurance

| Check | Observed | Assessment |
|---|---:|---|
| Number of monthly-history records | 34 | Pass: 12 + 12 + 10 |
| Distinct (year, month) pairs | 34 | No duplicates |
| Calendar 2024 total | 588,136 | Source history |
| Calendar 2025 total | 542,750 | Source history |
| Jan–Oct 2025 total | 453,308 | Matched period |
| Jan–Oct 2026 total | 499,237 | Matched period |
| Year-over-year Jan–Oct change | +10.1% | 45,929 additional rides |
| Sum of Amtrak FY2025 Maine station ons+offs | 414,734 | Agrees with factsheet |
| May 2026 NNEPRA history - board actual | +6 | 46,036 vs 46,030 |
| June 2026 NNEPRA history - board actual | +74 | 50,312 vs 50,238 |

**Resolution:** Preserve the two NNEPRA sources separately. The board monthly actuals are used ONLY for its operating budget comparison; the route-history series is used ONLY for the seasonality analysis. A reconciliation table makes the difference visible.

## Appropriate conclusions

*Observed*: peak summer 2026 monthly ridership; 2026 Jan–Oct year-over-year growth; endpoint/customer OTP gaps; budget variances; station activity concentration.

*Not demonstrated*: cause of delays; growth in 2026 full-year totals; train crowding; passenger load factors; winter cancellations; the effectiveness of specific expansion proposals; day-of-week ridership.

## Note on authoring

Source numbers were independently transcribed into the project workbook and reviewed against publicly accessible source tables. SQL, analysis, reporting and visualization were prepared with AI assistance.
