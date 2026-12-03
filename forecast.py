"""Backtest a weekday demand forecast against an overall mean."""
import argparse
import csv
from collections import defaultdict
from datetime import date
from statistics import mean


def evaluate(path, holdout):
    with open(path, newline="", encoding="utf-8") as source:
        reader = csv.DictReader(source)
        if reader.fieldnames != ["date", "orders"]:
            raise ValueError("Expected CSV header: date,orders")
        rows = []
        for row in reader:
            try:
                day = date.fromisoformat(row["date"])
                orders = int(row["orders"])
            except (ValueError, TypeError) as exc:
                raise ValueError(f"Invalid date or order count on line {reader.line_num}") from exc
            if orders < 0 or None in row:
                raise ValueError(f"Invalid order row on line {reader.line_num}")
            if rows and (day - rows[-1][0]).days != 1:
                raise ValueError("Dates must be consecutive and ascending")
            rows.append((day, orders))

    if holdout < 1 or len(rows) - holdout < 7:
        raise ValueError("Provide at least seven training days and one holdout day")

    training, testing = rows[:-holdout], rows[-holdout:]
    by_weekday = defaultdict(list)
    for day, orders in training:
        by_weekday[day.weekday()].append(orders)

    weekday_means = {day: mean(counts) for day, counts in by_weekday.items()}
    baseline = mean(orders for _, orders in training)
    weekday_mae = mean(abs(orders - weekday_means[day.weekday()]) for day, orders in testing)
    baseline_mae = mean(abs(orders - baseline) for _, orders in testing)
    return weekday_mae, baseline_mae


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv")
    parser.add_argument("--holdout", type=int, default=7)
    args = parser.parse_args()
    try:
        weekday_mae, baseline_mae = evaluate(args.csv, args.holdout)
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    print(f"Weekday mean MAE: {weekday_mae:.2f} orders")
    print(f"Overall mean MAE: {baseline_mae:.2f} orders")


if __name__ == "__main__":
    main()
