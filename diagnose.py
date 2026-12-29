"""Reproduce the supplementary aggregates for the reference dataset."""
import json
from pathlib import Path
import sys

import pandas as pd

details = {}
from study import evaluate

data = pd.read_csv(sys.argv[1])
months = pd.to_datetime(data.date).dt.to_period("M")
for end in sorted(months.unique())[5:]:
    details[str(end)] = evaluate(data[months <= end])
result = evaluate(data)

if result != json.loads(Path(__file__).with_name("results.json").read_text()):
    sys.exit("Reference metrics differ. Check source version and dependencies.")
print(json.dumps(details, indent=2))
