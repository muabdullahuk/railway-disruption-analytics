# Does monthly weather help classify reported incidents?

![Does adding weather improve the ranking?](figure.svg)

**Result.** Across 157 held-out railway incidents, adding weather to a station-only logistic model slightly reduced average precision from 0.301 to 0.297. The positive fraction was 0.287. There is little evidence here that these monthly summaries add predictive value.

| Features | ROC AUC | Average precision |
|---|---:|---:|
| Station | 0.5324 | 0.3006 |
| Station and weather | 0.5301 | 0.2968 |

Train on 464 earlier records and test on October–December 2024. Splitting by month keeps station-month weather observations from crossing that boundary. The small number of distinct station-months limits precision. The target is an incident type among reported offences. The study cannot estimate train delays or incident rates without delay labels and exposure data.

## Why the sample size differs from the original project

The university project tested 125 of the 621 incidents. This follow-up instead reserves every incident from October through December 2024, giving 157 test records. The later split asks whether weather helps rank disorder reports in unseen months. Its average precision cannot be compared directly with the original model’s count of false alarms at a fixed threshold.

## Input contract

Supply date, station, disorder_flag (0/1), temperature_avg_c, humidity_avg and precipitation. The latter three are monthly aggregates. Crime type is intentionally excluded because it determines the label.

## Stability over time

Each of six checks trains on all earlier observed months and tests on the next three. Adding weather improved average precision in three windows and reduced it in three. The windows overlap, so they cannot be treated as independent trials. The chart subtracts station-only average precision from the combined score, in percentage points. Monthly summaries may be unavailable when an incident occurs.

The chart can be regenerated without private records. Install the optional plotting dependency with `python -m pip install matplotlib==3.10.8` and run `python figure.py` from the repository root.

With the original input, replace `study.py` in the run command below with `diagnose.py` to reproduce [the supplementary results](diagnostics.json). The script checks the main metrics before printing the aggregates.

## Run locally

Use Python 3.12 in a fresh virtual environment from the repository root.

```bash
python -m pip install -r requirements.txt
python -m unittest -v
python study.py /path/to/final_merged_dataset.csv
```

## Provenance and scope

Independent extension of my crime-data and classification contribution to a University of Westminster group brief involving LNER. The original team supplied complementary weather and football work. This repository contains a new time-based comparison. No employer affiliation or operational deployment is implied. Group files remain private.
