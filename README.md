<p align="center"><a href="https://taza.ae/research/studies/dubai-sea-and-air-temperature/?utm_source=github&utm_medium=referral&utm_campaign=dubai-sea-and-air-temperature&utm_content=cover"><img src="cover.jpg" alt="In 37 years the closest spring and autumn months in Dubai had mean coastal air temperatures within 1 °C. The autumn sea estimate was warmer every time, by a median 3.60 °C." width="100%"></a></p>

# How much warmer is the sea off Dubai in autumn at similar air temperatures?

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25669657.svg)](https://doi.org/10.5281/zenodo.25669657) &nbsp; **1981–2025** · [Read the study on Taza](https://taza.ae/research/studies/dubai-sea-and-air-temperature/) · [Research library](https://taza.ae/research/studies/)

**[Try the interactive comparison](https://taza.ae/research/desk/dubai-sea-and-air-temperature/explore.html)** · [Hugging Face](https://huggingface.co/datasets/taza-ae/dubai-sea-and-air-temperature) · [Notebook](study.ipynb) · [Source CSV](data.csv) · [Method](METHOD.md) · [العربية](#بالعربية)

**Pick two months in Dubai with almost the same air temperature, one in spring and one in autumn. In 37 years with a match within 1 °C, the sea was warmer in autumn every time.** The median difference in the offshore estimates was **3.60 °C**.

In 2022, for instance, the air at Dubai’s coastal grid point averaged 30.42 °C in May and 30.17 °C in October. The sea off Jumeirah went the other way, from an estimated 27.87 °C to 31.67 °C. The air had cooled by a quarter of a degree. The water was 3.80 degrees warmer.

A visitor choosing a beach month on air temperature alone would miss a second seasonal calendar. One of the closest matches for **May’s sea** is November, when the air is almost five degrees cooler.

[Compare 540 months](data.csv) · [See the paired months for every year](matched.csv) · [Monthly averages](calendar.csv) · [Annual peaks](peaks.csv) · [Method](METHOD.md)

## One spring month and one autumn month per year

For each year from 1981 through 2025, Taza compared March, April and May with September, October and November. That gives nine possible pairs per year. We picked the closest pair on **air temperature alone**, then looked up the sea estimates.

The air readings were within one degree in 37 of the 45 years. Among those 37 matches, even the smallest autumn advantage in water temperature was **1.75 °C**. The largest was **5.36 °C**. Allow the remaining eight years back in and the direction still holds, with a median of 3.52 °C across all 45.

![Every closest air match had a positive autumn sea difference. The 37 pairs within 1 °C in air are marked separately.](chart.svg)

The sea figure is a sample of three dates a month at one offshore point in the Copernicus ERA5 weather reconstruction. The air figure is a monthly mean at a neighbouring grid point that includes both land and sea. The pairing describes a broad seasonal difference. An afternoon in the shallows at a particular beach could look quite different.

| Year | Closest months | Spring air | Autumn air | Spring sea | Autumn sea | Sea difference |
|---|---|---:|---:|---:|---:|---:|
| 1983 | Apr and Nov | 23.71 | 24.38 | 23.01 | 28.37 | +5.36 |
| 1985 | Apr and Nov | 25.95 | 25.99 | 25.30 | 28.67 | +3.37 |
| 2021 | May and Oct | 31.59 | 31.13 | 29.47 | 32.29 | +2.82 |
| 2022 | May and Oct | 30.42 | 30.17 | 27.87 | 31.67 | +3.80 |
| 2023 | May and Oct | 30.82 | 31.29 | 28.61 | 32.91 | +4.30 |
| 2024 | May and Oct | 31.03 | 31.61 | 28.86 | 32.08 | +3.22 |
| 2025 | May and Oct | 32.05 | 30.53 | 30.33 | 31.82 | +1.49 |

All temperatures are in °C. The 2025 pair is worth keeping in view. Its air difference of 1.52 °C disqualifies it from the closest 37. It also produced the smallest sea difference in the entire 45-year series.

## Would a fixed pair of months tell the same story?

Someone choosing travel dates in advance cannot know which two months will come closest on air temperature. We therefore repeated the comparison with the same months every year, including a pair that falls outside the original spring window.

| Move from | Change in mean coastal air | Change in mean sea estimate | Years with warmer water in the later month |
|---|---:|---:|---:|
| April to November | −0.83 °C | +3.31 °C | 45 of 45 |
| May to October | −0.77 °C | +3.06 °C | 45 of 45 |
| June to September | −0.07 °C | +1.61 °C | 45 of 45 |
| May to November | −4.84 °C | +0.02 °C | 25 of 45 |

The June–September pair is particularly close on air. Across the 45 years the mean air temperature was 32.93 °C in June and 32.87 °C in September. The sea averaged 31.44 °C and 33.05 °C respectively. Even in the year with the smallest difference, September’s sea was 0.30 °C warmer.

The last row answers the question in reverse. **For similar water with cooler air, compare May with November.** Their long-run sea estimates are just two hundredths of a degree apart after rounding. That tiny gap says little about any one year. November’s estimate ranged from 1.79 °C below May’s to 1.59 °C above it.

![The May and November sea estimates average 28.48 and 28.50 °C. Their coastal air means are almost five degrees apart.](seasons.svg)

## The full beach calendar

The sea runs cooler than coastal air in each of the 45 Aprils, Mays, Junes and Julys. By October the relationship has reversed in all 45 years. September is where the average conceals a split. The sea was warmer in 30 Septembers, yet in just two of the most recent ten.

| Month | Mean coastal air, °C | Mean sea, °C | Sea minus air, °C | Years sea warmer | Mean sea in 2016–25, °C |
|---|---:|---:|---:|---:|---:|
| January | 19.87 | 22.49 | +2.62 | 45 | 22.68 |
| February | 20.63 | 21.68 | +1.05 | 42 | 21.86 |
| March | 22.96 | 22.66 | −0.30 | 15 | 23.14 |
| April | 26.66 | 25.19 | −1.48 | 0 | 25.65 |
| May | 30.67 | 28.48 | −2.19 | 0 | 28.77 |
| June | 32.93 | 31.44 | −1.50 | 0 | 32.13 |
| July | 34.72 | 32.99 | −1.73 | 0 | 33.57 |
| August | 34.90 | 33.65 | −1.26 | 1 | 34.01 |
| September | 32.87 | 33.05 | +0.18 | 30 | 33.31 |
| October | 29.90 | 31.54 | +1.64 | 45 | 31.86 |
| November | 25.84 | 28.50 | +2.66 | 45 | 28.80 |
| December | 21.90 | 25.13 | +3.23 | 45 | 25.43 |

The first four numerical columns cover 1981–2025. Changes use unrounded means. The short final window gives a more recent comparison. Each year has equal weight within each month.

**Does the sea always peak later than the air?** In 22 years the highest estimates came in the same calendar month. The sea peaked later in 20 years and earlier in three. August took the highest sea reading in 36 years, July in six and September in three. The spring–autumn difference is much more consistent than the order of the summer peaks.

## More months at 32 °C

Between the first and last ten years in the study, the count of months with a sea estimate of at least 30 °C moved only from 49 to 51. Set the line at **32 °C** and it rose from **28 to 41 months out of 120**. At 33 °C the count more than doubled.

![Of 120 months in each decade, 28 reached 32 °C in 1981–1990 and 41 did in 2016–2025. Counts are shown for five cutoffs.](thresholds.svg)

| Years | At least 30 °C | At least 31 °C | At least 32 °C | At least 33 °C | At least 34 °C |
|---|---:|---:|---:|---:|---:|
| 1981–90 | 49 | 43 | 28 | 13 | 2 |
| 1991–2000 | 49 | 43 | 31 | 17 | 3 |
| 2001–10 | 50 | 49 | 34 | 23 | 3 |
| 2011–20 | 50 | 49 | 34 | 24 | 2 |
| 2016–25 | 51 | 50 | 41 | 27 | 7 |

In the latest decade, July, August and September accounted for 30 of the 41 months at or above 32 °C. The other eleven came from June, seven times, and October, four. The final two rows share five years. The comparison describes a change in the frequency of monthly estimates crossing a line. It gives no count of individual hot days, no cause for the change and no recommendation about swimming.

## How much does the air point matter?

Tighten the coastal air tolerance to half a degree and **22 pairs** remain. Their median water difference is about 3.77 °C. Changing the location used for air temperature also changes which months qualify.

| Air comparison | Pairs within 1 °C | Median autumn sea advantage |
|---|---:|---:|
| Coast | 37 | 3.60 °C |
| West coast | 39 | 3.45 °C |
| Suburbs | 28 | 4.61 °C |
| Inland | 29 | 4.79 °C |

The inland pairing can select March against November, or April against October. The months are different because the air series is different. **All four comparisons reuse the same offshore water point.** They cannot tell us which beach has warmer water.

## What would a thermometer at the beach show?

The [ERA5 reconstruction](https://doi.org/10.24381/cds.adbb2d47) estimates conditions over a grid. The water point is at 25.25° N, 55.00° E and the primary air point lies a quarter of a degree east. In [Taza’s source table](https://github.com/taza-ae/dubai-climate/blob/f977508e8b3fce16d9433938e0bd4a431b3c3958/DATA.md), the sea estimate averages the 5th, 15th and 25th at 16:00 Dubai time. Local depth, shore conditions and changes between those dates are outside this comparison. For a quoted figure, keep the words “offshore estimate” and the dates with it.

## بالعربية

<p dir="rtl" lang="ar">قارنّا في كل سنة بين ١٩٨١ و٢٠٢٥ شهرين من الربيع والخريف في دبي كان متوسط حرارة الهواء الساحلي فيهما الأقرب. في ٣٧ سنة لم يتجاوز الفارق درجة مئوية واحدة، وكان البحر قبالة دبي أدفأ في الخريف في كل مرة، وبلغ وسيط الفارق ٣٫٦ درجات مئوية.</p>

<p dir="rtl" lang="ar">تقارب متوسط حرارة سطح البحر في مايو ونوفمبر عند نحو ٢٨٫٥ درجة مئوية، مع أن الهواء في نوفمبر كان أبرد بنحو ٤٫٨ درجات. وبلغ تقدير حرارة البحر ٣٢ درجة على الأقل في ٤١ شهراً من أصل ١٢٠ بين ٢٠١٦ و٢٠٢٥، مقابل ٢٨ شهراً بين ١٩٨١ و١٩٩٠. يعتمد تقدير كل شهر على ثلاث قراءات من نموذج ERA5 في نقطة بحرية واحدة، وقد تختلف الحرارة عند الشاطئ.</p>

## What is in this release

Which two months would you compare for a beach trip? [Open the tool](https://taza-ae-dubai-data-desk.static.hf.space/dubai-sea-and-air-temperature/explore.html) to change the inputs, download the selected rows or share the comparison. The [complete kit](https://taza-ae-dubai-data-desk.static.hf.space/dubai-sea-and-air-temperature/dubai-sea-and-air-temperature.zip) includes an offline copy in `explore.html`.

**Main table · 540 rows** · [CSV](data.csv) · [JSON](records.json) · [Parquet](data.parquet) · [Field definitions](DATA-DICTIONARY.md) · [Schema](datapackage.json)

- [calendar.csv](calendar.csv) · 84 rows
- [matched.csv](matched.csv) · 180 rows
- [peaks.csv](peaks.csv) · 45 rows

### Reproduce the analysis

Run `python3 build.py --check` from the extracted folder. [METHOD.md](METHOD.md) describes the inputs, requirements and checks. The [notebook](study.ipynb) works with the local tables. Run `python3 notebook.py` for the same calculation in a terminal.

### Charts and syndication

[High-resolution PNG](chart.png) · Editable SVGs · [Chart](chart.svg) · [Seasons](seasons.svg) · [Thresholds](thresholds.svg)

[Download the story metadata](story.json) for the key result, scope, limitations and attribution. Use the following HTML to publish a chart with a credit and a link to the interactive version.

```html
<iframe title="How much warmer is the sea off Dubai in autumn at similar air temperatures?" src="https://taza.ae/research/desk/dubai-sea-and-air-temperature/embed.html" width="100%" height="720" loading="lazy" referrerpolicy="no-referrer" style="border:0"></iframe>
<p>Source · <a href="https://taza.ae/research/studies/dubai-sea-and-air-temperature/">Taza Research (taza.ae)</a> · How much warmer is the sea off Dubai in autumn at similar air temperatures?<br>Data from Copernicus Climate Change Service · ERA5.</p>
```

> [Taza Research (taza.ae)](https://taza.ae/research/studies/dubai-sea-and-air-temperature/), “How much warmer is the sea off Dubai in autumn at similar air temperatures?” v1.0.0. Data from Copernicus Climate Change Service · ERA5. https://doi.org/10.5281/zenodo.25669657

[Data and artwork terms](NOTICE.md) · [Software licence](LICENSE) · [Citation](CITATION.cff) · [File checksums](SHA256SUMS)

### Related Taza studies

- [How often can satellites see water at Al Qudra and Hatta?](https://github.com/taza-ae/dubai-lakes-from-space)
- [Which Dubai airport is hotter at dawn and in the afternoon?](https://github.com/taza-ae/dubai-two-airports-weather)
- [Taza Data Desk · all studies and downloads](https://taza-ae-dubai-data-desk.static.hf.space/)
