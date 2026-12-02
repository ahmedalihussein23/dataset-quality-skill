---
name: dataset-quality
description: Profile a local CSV for schema shape, missing cells, duplicate rows, constant columns, and numeric ranges without printing example records. Use before exploratory analysis or baseline modeling when the dataset is authorized for local inspection.
---

# Dataset quality profile

Use `scripts/profile_csv.py` with Python 3.9+ and the path to an authorized CSV.

1. Confirm the dataset source, license, and permission for local analysis before reading it.
2. Run `python scripts/profile_csv.py DATA.csv --format markdown`.
3. Review row cap, parse errors, missingness, duplicates, constant columns, and numeric summaries.
4. Do not treat this report as evidence that data leakage is absent. Inspect feature timing, identifiers, split strategy, provenance, and target construction separately.
5. Do not print or publish raw rows. The script intentionally reports column names and numeric summaries, but column names may themselves be sensitive.
6. Document the source/license and any sampling or truncation in downstream work.

The script supports CSV only. It does not infer semantics, fairness, representativeness, label quality, or privacy risk.
