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

---

## Tech stack and module map

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Standard library only](https://img.shields.io/badge/Dependencies-standard%20library%20only-2c5364)
![GitHub](https://img.shields.io/badge/GitHub-marbdalftah72--spec-181717?logo=github&logoColor=white)
![LinkedIn](https://img.shields.io/badge/LinkedIn-Ammar-0A66C2?logo=linkedin&logoColor=white)

| Area | Module | What it covers |
| --- | --- | --- |
| Domain | `hotel_booking_analytics/models.py` | Rooms, rate plans, guests, bookings |
| Inventory | `hotel_booking_analytics/inventory.py` | Availability calendar, housekeeping / maintenance blocking |
| Pricing | `hotel_booking_analytics/pricing.py` | Seasonality, weekend, occupancy, length-of-stay, promo codes |
| Analytics | `hotel_booking_analytics/analytics.py` | ADR, RevPAR, occupancy, channel mix |
| Forecasting | `hotel_booking_analytics/forecasting.py` | Moving average, exponential smoothing, linear trend, pickup curves |
| Segmentation | `hotel_booking_analytics/segmentation.py` | Guest value, RFM, channel, room type, lead time, length of stay |
| Risk | `hotel_booking_analytics/risk.py` | Cancellation / no-show risk scoring, policy refunds |
| Reporting | `hotel_booking_analytics/reporting.py` | Markdown, HTML and text reports |
| Persistence | `hotel_booking_analytics/persistence.py` | JSON persistence, CSV import/export |
| Interfaces | `hotel_booking_analytics/api.py`, `hotel_booking_analytics/cli.py` | In-process API (`HotelAPI`) and CLI |

Start with the [usage guide](docs/usage-guide.md), then the
[architecture](docs/architecture.md), [API](docs/api.md),
[metrics](docs/metrics.md) and [pricing](docs/pricing.md) guides.

Author: Ammar — AI Engineer ·
[Portfolio](https://marbdalftah72-spec.github.io/portfolio/) ·
[LinkedIn](https://www.linkedin.com/in/ammar-abdelfattah-ai/) ·
[GitHub](https://github.com/marbdalftah72-spec)
