"""Simple value stock screener: filters companies by P/E, ROE and debt-to-equity."""
import argparse
import csv


def passes(row, max_pe, min_roe, max_de):
    """Return True if a company meets all three value criteria."""
    try:
        pe = float(row["pe"])
        roe = float(row["roe"])
        de = float(row["debt_to_equity"])
    except ValueError:  # skip companies with missing data
        return False
    # A negative P/E means losses; negative D/E means negative equity.
    return 0 < pe <= max_pe and roe >= min_roe and 0 <= de <= max_de


def screen(rows, max_pe=15, min_roe=15, max_de=1):
    """Return the passing companies, cheapest P/E first."""
    picks = [r for r in rows if passes(r, max_pe, min_roe, max_de)]
    return sorted(picks, key=lambda r: float(r["pe"]))


def main():
    parser = argparse.ArgumentParser(description="Screen stocks for value.")
    parser.add_argument("file", nargs="?", default="sample_data.csv")
    parser.add_argument("--max-pe", type=float, default=15)
    parser.add_argument("--min-roe", type=float, default=15, help="percent")
    parser.add_argument("--max-de", type=float, default=1)
    args = parser.parse_args()

    with open(args.file, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    picks = screen(rows, args.max_pe, args.min_roe, args.max_de)
    print(f"{len(picks)} of {len(rows)} companies passed\n")
    print(f"{'Ticker':<8}{'P/E':>8}{'ROE %':>8}{'D/E':>8}")
    for r in picks:
        print(f"{r['ticker']:<8}{float(r['pe']):>8.1f}"
              f"{float(r['roe']):>8.1f}{float(r['debt_to_equity']):>8.2f}")


if __name__ == "__main__":
    main()
