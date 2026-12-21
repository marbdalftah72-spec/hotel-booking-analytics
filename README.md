# Hotel Booking Analytics

Author: Ammar — AI Engineer

A runnable, Python-stdlib-only analytics platform for hotel bookings:
inventory, guests, reservations, pricing, revenue, occupancy, forecasting,
segmentation, cancellation analysis, reporting, persistence, CLI and API.

## Quick start
```bash
python -m hotel_booking_analytics.cli demo
python -m hotel_booking_analytics.cli report --format text
python -m unittest discover -s tests -v
```

## Features
- Rooms, rate plans, guests, bookings with lifecycle validation
- Overlap / double-booking prevention, capacity checks
- Dynamic pricing: seasonality, weekend, occupancy, length-of-stay, promo codes
- Revenue: ADR, RevPAR, occupancy, GOPPAR-style, channel mix
- Forecasting: moving average, exponential smoothing, linear trend, pickup curves
- Segmentation: guest value, RFM, channel, room type, lead time, LOS
- Cancellation / no-show risk scoring and policy refunds
- Housekeeping / maintenance blocking, availability calendar
- JSON persistence, CSV import/export, Markdown/HTML/text reports
- CLI + in-process API (`HotelAPI`)

No external dependencies. Python 3.10+.
