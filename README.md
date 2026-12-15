
# FactoryLens

A Python toolkit for industrial data analysis and quality assessment.

FactoryLens provides simple and practical utilities for inspecting industrial datasets, validating sensor measurements, and detecting statistical anomalies.

## Features

- **Data Profiling:** Inspect dataset dimensions, missing values, duplicate rows, data types, and memory usage.
- **Range Validation:** Identify sensor measurements outside configured operational limits.
- **Z-Score Anomaly Detection:** Detect statistically unusual numerical observations using the Z-Score method.

## Installation

```bash
pip install factorylens
```

## Quick Start

```python
import pandas as pd

from factorylens import (
    profile_data,
    validate_ranges,
    detect_zscore_anomalies,
)

df = pd.DataFrame({
    "temperature": [70, 71, 72, 70, 73, 71, 72, 74, 70, 150],
    "pressure": [100, 102, 101, 100, 99, 103, 101, 102, 100, 150],
})

# 1. Generate a data quality report
report = profile_data(df)
print(report)

# 2. Validate sensor operating ranges
limits = {
    "temperature": (0, 100),
    "pressure": (90, 110),
}

violations = validate_ranges(df, limits)
print(violations)

# 3. Detect statistical anomalies
anomalies = detect_zscore_anomalies(
    df,
    columns=["temperature", "pressure"],
    threshold=2.0,
)
print(anomalies)
```

## Requirements

- Python 3.11 or newer
- Pandas 2.0 or newer

## Development

Clone the repository and install development dependencies:

```bash
pip install -e ".[dev]"
```

Run the test suite:

```bash
pytest -v
```

Run code quality checks:

```bash
ruff check .
```

## Current Status

**Version: 0.1.0**

FactoryLens is under active development. The initial release focuses on basic industrial data quality assessment and statistical anomaly detection.

## Roadmap

Planned improvements include:

- Additional anomaly detection methods
- Industrial time-series analysis
- Data preprocessing utilities
- Visualization and reporting
- More comprehensive validation tools

## License

This project is licensed under the MIT License.

See the [LICENSE](LICENSE) file for details.
