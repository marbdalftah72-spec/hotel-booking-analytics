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

---

## 🖼️ Project Snapshot

![Hotel Booking Analytics cover](https://capsule-render.vercel.app/api?type=waving&color=0:0f2027,50:203a43,100:2c5364&height=160&section=header&text=Hotel%20Booking&fontSize=38&fontColor=ffffff&animation=fadeIn)

![Hotel Booking Analytics repository card](https://github-readme-stats.vercel.app/api/pin/?username=marbdalftah72-spec&repo=hotel-booking-analytics&theme=tokyonight&hide_border=true)

[🌐 Portfolio](https://marbdalftah72-spec.github.io/portfolio/) · [💼 LinkedIn](https://www.linkedin.com/in/ammar-abdelfttah-4279b0325/) · [🐙 GitHub Profile](https://github.com/marbdalftah72-spec)

---

## Documentation and logo

![Hotel Booking Analytics logo](assets/logo.svg)

- [Documentation index](docs/README.md) — architecture, API, metrics, and pricing guides
- [Validation guide](docs/validation-guide.md) — run the demo, generate a report, and execute the test suite
- [License](LICENSE)
