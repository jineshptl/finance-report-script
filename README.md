# Finance Report Script

[![Security](https://github.com/jineshptl/finance-report-script/actions/workflows/security.yml/badge.svg?branch=main)](https://github.com/jineshptl/finance-report-script/actions/workflows/security.yml)

Checked by [security-platform](https://github.com/jineshptl/security-platform).

Reads a CSV and prints totals. Uses fake data.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python report.py
```

## How it works

    transactions.csv -> report.py -> totals
    pull request -> scan -> merge

## Files

- `report.py`: adds up the amounts
- `transactions.csv`: fake data
- `requirements.txt`: packages with exact versions, the scan reads this
- `.github/workflows/security.yml`: runs the security scan
