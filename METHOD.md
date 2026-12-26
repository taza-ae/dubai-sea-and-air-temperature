# Matching two seasons on coastal air temperature

## Origin

The [input extract](inputs/monthly.csv) comes from [Taza’s pinned monthly climate table](https://raw.githubusercontent.com/taza-ae/dubai-climate/f977508e8b3fce16d9433938e0bd4a431b3c3958/data/monthly.csv). Its original SHA-256 is `3f71f56b7906bfe89d131ea2f5f6c164585f6fc973d199b6e9644cf5cb1d5bde`. Keep 1981–2025, require `complete=1` and `sea_temp_samples=3`, pivot `tmean_c` into four point columns by year and month, and keep the one common `sea_temp_c` value per month. This yields 540 unique months. [Upstream definitions](https://github.com/taza-ae/dubai-climate/blob/f977508e8b3fce16d9433938e0bd4a431b3c3958/DATA.md) and [processing](https://github.com/taza-ae/dubai-climate/blob/f977508e8b3fce16d9433938e0bd4a431b3c3958/METHOD.md) describe the hourly data and the station checks.

[ERA5](https://doi.org/10.24381/cds.adbb2d47) provides both variables. Air comes through [Open-Meteo’s open archive](https://doi.org/10.5281/zenodo.7970649) and the sea through [Google ARCO-ERA5](https://github.com/google-research/arco-era5). Taza’s source series and original derived tables are CC BY 4.0.

Contains modified Copernicus Climate Change Service information 2026. Neither the European Commission nor ECMWF is responsible for any use that may be made of the Copernicus information or data it contains.

## What each temperature represents

| Point | Latitude N | Longitude E | ERA5 land fraction | Value |
|---|---:|---:|---:|---|
| Sea | 25.25 | 55.00 | 0.00 | Sea surface at 12:00 UTC on the 5th, 15th and 25th, averaged |
| Coast | 25.25 | 55.25 | 0.42 | Monthly mean of 2 m air temperatures |
| Coast west | 25.00 | 55.00 | 0.48 | Same air measure |
| Suburbs | 25.00 | 55.25 | 0.86 | Same air measure |
| Inland | 25.00 | 55.50 | 1.00 | Same air measure |

The sea and air series differ in sampling and position. The grid interval is 0.25°. Air covers the Dubai calendar month. Sea samples are at 16:00 local time. Comparing the two gives a descriptive contrast between estimates. It cannot isolate a physical mechanism. No daily or hourly sea temperatures can be recovered from these tables.

## Calculations and files

- [data.csv](data.csv) and [records.json](records.json) have one row per `year` and `month`, with January numbered 1. `sea_c` is the offshore estimate, and fields ending in `_air_c` are the four monthly air means. `sea_minus_air_c` subtracts coast air from the offshore estimate. All temperatures are in °C.
- [matched.csv](matched.csv) has one row per year and air point. Make nine same-year pairs of March, April or May with September, October or November. Minimise absolute air difference to the source precision of 0.01 °C. Ties choose earlier spring, then earlier autumn. Only after selection, compare the sea values for those months. The `spring` and `autumn` fields are month numbers. The two change fields subtract spring from autumn. A tolerance of 1 °C means retaining selected pairs where the absolute air change is at most 1 °C. Every retained year has equal weight. The median averages the central two values for even sample sizes.
- [calendar.csv](calendar.csv) aggregates by calendar month within seven overlapping windows, inclusive of `first` and `last`. The mean sea and coast air values and mean gap weight each year equally. `sea_warmer` counts strict positive differences. `sea_ge30` through `sea_ge34` count years reaching the stated sea threshold for that month.
- [peaks.csv](peaks.csv) lists the earliest maximum month and its temperature for coast air and offshore water each year. `lag_months` subtracts the air month number from the sea month number. The threshold columns count months in that year. Higher thresholds are nested within lower ones.

## Rebuild

From the repository root run `python3 build.py --check` with Python 3.9 or later. The script verifies the input digest, recalculates the tables and three figures offline, and checks them byte for byte. Omit the flag to regenerate. [notebook.py](notebook.py) independently matches all nine pairs with decimal arithmetic. These windows and thresholds are comparisons within the same series. They do not establish long-term trend significance.
