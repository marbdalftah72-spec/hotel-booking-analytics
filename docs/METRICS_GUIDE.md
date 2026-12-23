# Metrics Guide — Hotel Booking Analytics

<p align="center"><img src="../assets/logo.svg" alt="Hotel Booking Analytics logo" width="120"></p>

This guide explains, in plain terms, the revenue and occupancy metrics the
platform already computes (see the Features list in the project README).
It documents definitions only — it does not report results from any dataset.

## Core metrics

| Metric | Definition | What it tells you |
|---|---|---|
| Occupancy | Rooms sold / rooms available | How full the property is for a period |
| ADR (Average Daily Rate) | Room revenue / rooms sold | Average price achieved per sold room |
| RevPAR | Room revenue / rooms available (= ADR x Occupancy) | Revenue earned per available room, combining price and occupancy |
| Channel mix | Share of bookings/revenue per booking channel | Which channels actually produce revenue |
| Lead time | Days between booking date and arrival date | How far ahead guests book |
| Length of stay (LOS) | Nights per booking | Stay pattern of guests |
| Cancellation / no-show rate | Cancelled or no-show bookings / total bookings | Revenue at risk from lost bookings |

## How the pieces fit together

- **Inventory and lifecycle first:** rooms, rate plans, guests and bookings
  are validated (including overlap / double-booking prevention and capacity
  checks) before any metric is computed, so the numbers rest on consistent
  booking states.
- **Pricing inputs:** dynamic pricing combines seasonality, weekend effects,
  occupancy, length of stay and promo codes.
- **Forecasting inputs:** moving average, exponential smoothing, linear trend
  and pickup curves estimate future occupancy from booking pace.
- **Segmentation views:** guest value / RFM, channel, room type, lead time
  and LOS break the same bookings down for targeted decisions.
- **Reporting outputs:** JSON persistence, CSV import/export and
  Markdown/HTML/text reports, through both the CLI and the in-process
  `HotelAPI`.

## Reading a report

1. Start with occupancy and RevPAR together — high ADR with low occupancy
   (or the reverse) can produce the same RevPAR for very different reasons.
2. Compare channel mix against cancellation rate per channel before judging
   a channel by volume alone.
3. Use lead-time and pickup views to see whether future dates are filling
   earlier or later than usual.

No external dependencies. Python 3.10+.
