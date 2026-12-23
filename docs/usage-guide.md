# Usage Guide — Hotel Booking Analytics

![Hotel Booking Analytics logo](../assets/logo.svg)

A practical walkthrough of the platform described in the project README:
inventory, guests, reservations, pricing, revenue, occupancy, forecasting,
segmentation, cancellation analysis, reporting, persistence, CLI and API.
Python 3.10+, standard library only — no external dependencies to install.

## 1. Run the demo

```bash
python -m hotel_booking_analytics.cli demo
python -m hotel_booking_analytics.cli report --format text
```

The demo exercises the booking lifecycle end to end: rooms and rate plans,
guest records, reservations with lifecycle validation, and overlap /
double-booking prevention with capacity checks.

## 2. Read the report

The text report surfaces the revenue and occupancy view of the property:

| Metric | What it tells you |
| --- | --- |
| ADR (average daily rate) | Room revenue divided by rooms sold |
| RevPAR | Room revenue divided by rooms available |
| Occupancy | Share of available rooms that were sold |
| Channel mix | Where bookings came from, by share |
| GOPPAR-style view | Gross operating profit per available room |

Deeper definitions live in [metrics.md](metrics.md); pricing rules
(seasonality, weekend, occupancy, length-of-stay, promo codes) are in
[pricing.md](pricing.md).

## 3. Explore the modules

| Module | Responsibility |
| --- | --- |
| `hotel_booking_analytics/models.py` | Core domain models |
| `hotel_booking_analytics/inventory.py` | Rooms, availability, housekeeping / maintenance blocking |
| `hotel_booking_analytics/pricing.py` | Dynamic pricing rules |
| `hotel_booking_analytics/analytics.py` | Revenue and occupancy analytics |
| `hotel_booking_analytics/forecasting.py` | Moving average, exponential smoothing, linear trend, pickup curves |
| `hotel_booking_analytics/segmentation.py` | Guest value, RFM, channel, room type, lead time, length of stay |
| `hotel_booking_analytics/risk.py` | Cancellation / no-show risk scoring and policy refunds |
| `hotel_booking_analytics/reporting.py` | Markdown, HTML and text reports |
| `hotel_booking_analytics/persistence.py` | JSON persistence, CSV import/export |
| `hotel_booking_analytics/api.py` | In-process API (`HotelAPI`) |
| `hotel_booking_analytics/cli.py` | Command-line interface |

Architecture overview: [architecture.md](architecture.md).
API reference: [api.md](api.md).

## 4. Run the tests

```bash
python -m unittest discover -s tests -v
```

## Author

Ammar — AI Engineer

- Portfolio: https://marbdalftah72-spec.github.io/portfolio/
- LinkedIn: https://www.linkedin.com/in/ammar-abdelfattah-ai/
- GitHub: https://github.com/marbdalftah72-spec
