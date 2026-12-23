# Value Stock Screener

A small Python tool that filters companies using three value-investing criteria.

| Metric | Default rule | What it checks |
|---|---|---|
| P/E | above 0, at most 15 | Price relative to earnings |
| ROE | at least 15% | Profit generated from shareholders' equity |
| Debt-to-equity | 0 to 1 | Level of borrowing |

## Run

Requires Python 3. No extra packages.

    python screener.py
    python screener.py sample_data.csv --max-pe 12 --min-roe 18

## Data

`sample_data.csv` contains **made-up** companies for demonstration only.

## Limitations

The thresholds are simple and ignore differences between industries. This is a learning project, not investment advice.
