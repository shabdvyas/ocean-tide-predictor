# Ocean Tide Predictor

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Working-brightgreen)

Estimate tide times and spring/neap tides from the moon's cycle.

## Features

- Moon phase calculation from the 29.53-day lunar cycle
- Spring tide vs neap tide prediction with plain-English explanations
- Estimated high-tide times for today, any date, or a 7-day forecast
- Clear warning that results are estimates, not official tide tables

## How to Run

```bash
python3 ocean_tide_predictor.py
```

Requires Python 3.8+ and no extra packages (standard library only).

## Example Output

```
=== Ocean Tide Predictor ===

1. Today's tides
2. Predict a date
3. 7-day forecast
0. Exit
Choose an option: 1

Date: 2026-12-07 (Monday)
Moon: Waxing Crescent (age 4.2 days)
Tide: Mid-range tide - Between spring and neap - moderate range.
Estimated high tides: 07:15 and 19:40
Low tides fall roughly 6 hours after each high tide.
Note: estimates only - check your local tide table before visiting the coast.
```

## Author

Shabd Vyas
