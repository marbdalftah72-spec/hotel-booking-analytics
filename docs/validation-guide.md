# Validation Guide

Use this guide to confirm a fresh checkout works before changing code.
Everything runs on the Python standard library; no installation step and no
network access are required (Python 3.10+).

## 1. Run the demo

```bash
python -m hotel_booking_analytics.cli demo
```

Expected: the command exits with status 0 and prints a demo summary built from
the bundled sample data (`hotel_booking_analytics/sample_data.py`).

## 2. Generate a report

```bash
python -m hotel_booking_analytics.cli report --format text
```

Expected: a text report covering revenue metrics such as ADR, RevPAR, and
occupancy. Markdown and HTML output are also supported by the reporting layer
(`hotel_booking_analytics/reporting.py`).

## 3. Run the test suite

```bash
python -m unittest discover -s tests -v
```

Expected: every discovered test passes. A failure here means the checkout is
not in a known-good state; fix that before adding features.

## What the checks exercise

- Booking lifecycle validation, capacity checks, and overlap prevention
  (`inventory.py`, `validation.py`)
- Dynamic pricing rules: seasonality, weekend, occupancy, length of stay,
  and promo codes (`pricing.py`)
- Revenue and segmentation calculations (`analytics.py`, `segmentation.py`)
- Forecasting methods (`forecasting.py`) and cancellation-risk scoring
  (`risk.py`)
- JSON persistence and CSV import/export round trips (`persistence.py`)

## Troubleshooting

- Import error for `hotel_booking_analytics`: run the commands from the repository root so the
  `hotel_booking_analytics` package is on the import path.
- Empty report output: re-run the demo first to confirm the sample data loads,
  then check the `--format` value (`text`, `markdown`, or `html`).
