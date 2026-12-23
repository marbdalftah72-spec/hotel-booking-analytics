# Documentation

Hotel Booking Analytics is a Python standard-library-only package for hotel
inventory, reservations, dynamic pricing, revenue metrics, forecasting,
segmentation, and cancellation-risk analysis. It runs on Python 3.10+ with no
external dependencies.

![Hotel Booking Analytics logo](../assets/logo.svg)

## Start here

| Guide | What it covers |
|---|---|
| [Architecture](architecture.md) | Package layout and how the modules fit together |
| [API](api.md) | The in-process `HotelAPI` surface |
| [Metrics](metrics.md) | ADR, RevPAR, occupancy, and channel-mix definitions |
| [Pricing](pricing.md) | Seasonality, weekend, occupancy, length-of-stay, and promo rules |
| [Validation guide](validation-guide.md) | How to run the demo, reports, and test suite |

## Quick commands

```bash
python -m hotel_booking_analytics.cli demo
python -m hotel_booking_analytics.cli report --format text
python -m unittest discover -s tests -v
```

## Module map

- `models.py`, `validation.py`, `errors.py` — domain records and lifecycle rules
- `inventory.py` — rooms, rate plans, availability, and double-booking prevention
- `pricing.py` — dynamic nightly-rate calculation
- `analytics.py`, `segmentation.py`, `risk.py` — revenue metrics, guest/channel
  segments, and cancellation or no-show risk scoring
- `forecasting.py` — moving average, exponential smoothing, linear trend, pickup
- `persistence.py`, `reporting.py` — JSON storage, CSV import/export, and
  Markdown/HTML/text reports
- `api.py`, `cli.py`, `sample_data.py` — programmatic API, command line, demo data

## License

See the [LICENSE](../LICENSE) file in the repository root.
