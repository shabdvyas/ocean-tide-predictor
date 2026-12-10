#!/usr/bin/env python3
"""Ocean Tide Predictor - estimate tide times and spring/neap tides.

Uses the lunar cycle (29.53 days between new moons) to estimate the moon's
phase for any date, then predicts whether tides are spring or neap and
rough high-tide times. Estimates only - always check local tide tables
before going near the sea.
"""

from datetime import date, timedelta

SYNODIC_MONTH = 29.53
# A known new moon: 6 January 2000, 18:14 UTC.
REFERENCE_NEW_MOON = date(2000, 1, 6)

PHASES = [
    (0.0, 1.84, "New Moon"),
    (1.84, 5.53, "Waxing Crescent"),
    (5.53, 9.22, "First Quarter"),
    (9.22, 12.91, "Waxing Gibbous"),
    (12.91, 16.61, "Full Moon"),
    (16.61, 20.30, "Waning Gibbous"),
    (20.30, 23.99, "Last Quarter"),
    (23.99, 27.68, "Waning Crescent"),
    (27.68, 29.53, "New Moon"),
]


def moon_age(target):
    """Days since the most recent new moon (0 to 29.53)."""
    days = (target - REFERENCE_NEW_MOON).days
    return days % SYNODIC_MONTH


def moon_phase(age):
    for start, end, name in PHASES:
        if start <= age < end:
            return name
    return "New Moon"


def tide_type(age):
    """Spring tides happen near new/full moon; neap tides near the quarters."""
    if age < 2.5 or 12.0 < age < 17.0 or age > 27.0:
        return "Spring tide", "Higher highs and lower lows - strong currents."
    if 5.0 < age < 10.0 or 20.0 < age < 24.5:
        return "Neap tide", "Smaller range between high and low water."
    return "Mid-range tide", "Between spring and neap - moderate range."


def estimate_high_tides(target):
    """Rough high-tide times: tides shift ~50 minutes later each day.

    Uses a fixed reference high tide of 06:00 on the reference new moon day.
    """
    days = (target - REFERENCE_NEW_MOON).days
    first_minutes = (6 * 60 + days * 50) % (12 * 60 + 25)
    second_minutes = (first_minutes + 12 * 60 + 25) % (24 * 60)
    times = sorted([first_minutes, second_minutes])
    return [f"{m // 60:02d}:{m % 60:02d}" for m in times]


def predict(target):
    age = moon_age(target)
    phase = moon_phase(age)
    name, note = tide_type(age)
    highs = estimate_high_tides(target)
    print(f"\nDate: {target.isoformat()} ({target.strftime('%A')})")
    print(f"Moon: {phase} (age {age:.1f} days)")
    print(f"Tide: {name} - {note}")
    print(f"Estimated high tides: {highs[0]} and {highs[1]}")
    print("Low tides fall roughly 6 hours after each high tide.")
    print("Note: estimates only - check your local tide table before visiting the coast.")


def predict_today():
    predict(date.today())


def predict_date_flow():
    raw = input("Enter a date (YYYY-MM-DD): ").strip()
    try:
        year, month, day = (int(part) for part in raw.split("-"))
        predict(date(year, month, day))
    except (ValueError, TypeError):
        print("Invalid date - use the format YYYY-MM-DD, e.g. 2026-12-25.")


def week_forecast():
    print("\n--- 7-Day Tide Forecast ---")
    today = date.today()
    for i in range(7):
        predict(today + timedelta(days=i))


def main():
    print("=== Ocean Tide Predictor ===")
    print("Estimate tides from the moon's cycle.")
    while True:
        print("\n1. Today's tides")
        print("2. Predict a date")
        print("3. 7-day forecast")
        print("0. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            predict_today()
        elif choice == "2":
            predict_date_flow()
        elif choice == "3":
            week_forecast()
        elif choice == "0":
            print("Stay safe by the sea!")
            break
        else:
            print("Invalid choice - try 1, 2, 3 or 0.")


if __name__ == "__main__":
    main()
