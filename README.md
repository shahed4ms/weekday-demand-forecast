# Weekday Demand Forecast

A shop can use this Python CLI to check whether weekday patterns improve on a single average when forecasting daily order volume.

## Setup and example

Use Python 3.8 or later. The project uses the standard library. The included CSV contains 21 days of synthetic shop orders with a weekly pattern and a small upward trend.

```csv
date,orders
2026-11-02,20
2026-11-03,21
```

From the repository root, run:

```sh
python3 forecast.py demo.csv --holdout 7
python3 -m unittest -v
```

```text
Weekday mean MAE: 1.50 orders
Overall mean MAE: 7.93 orders
```

## Skills demonstrated

The CLI validates consecutive dates and nonnegative order counts. It fits both averages on the first 14 days and computes mean absolute error on the final seven. Lower MAE means fewer orders of error per day on average. The tests exercise the CLI on the demo data and verify that a duplicate date fails with an error.

## Limitations

The demo intentionally has a weekly pattern. Its scores describe only the supplied synthetic data. The model has no holiday or promotion inputs and uses a single holdout period. Missing days must be resolved before evaluation.

## Resume bullet

Built and tested a Python demand-forecast backtest that compares weekday averages with an overall-mean baseline on a chronological holdout, achieving 1.50 vs. 7.93 orders MAE on synthetic data and rejecting duplicate dates.
