"""Check a sensor CSV against docs/interface-spec.md (Python 3.8+, no extra packages).
Usage: python src/validate.py INPUT.csv [OUTPUT.csv]
Exit code: 0 = all records valid, 1 = input rejected. The input is never modified."""
import csv, math, re, sys
from datetime import datetime

FIELDS = ["sample_id", "timestamp", "sensor", "value", "threshold", "status"]
UNITS = {"voltage": "V", "current": "A", "temperature": "degC"}
STATUSES = {"open", "pending", "closed"}

def check(row):
    errors = []
    if None in row:
        errors.append("too many columns")
    missing = [f for f in FIELDS if not (row.get(f) or "").strip()]
    errors += [f"{f}: missing" for f in missing]
    def bad(f, ok, why):
        if f not in missing and not ok(row[f]):
            errors.append(f"{f}: {why} (got '{row[f]}')")
    def is_time(s):
        try:
            datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ"); return True
        except ValueError:
            return False
    def is_number(s):
        try:
            return math.isfinite(float(s))
        except ValueError:
            return False
    bad("sample_id", lambda s: re.fullmatch(r"SAMPLE-\d{4}", s), "must be SAMPLE-NNNN")
    bad("timestamp", is_time, "must be YYYY-MM-DDTHH:MM:SSZ")
    bad("sensor", lambda s: s in UNITS, "unknown sensor")
    bad("value", is_number, "must be a finite number")
    bad("threshold", is_number, "must be a finite number")
    bad("status", lambda s: s in STATUSES, "unknown status")
    if "value" not in missing and row.get("sensor") in ("voltage", "current"):
        if is_number(row["value"]) and float(row["value"]) < 0:
            errors.append("value: must be >= 0 for this sensor")
    return errors

def main(path, out=None):
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        header, rows = reader.fieldnames, list(reader)
    if header != FIELDS:
        print(f"REJECTED: header must be {','.join(FIELDS)}"); return 1
    if not rows:
        print("REJECTED: no data records"); return 1
    results, seen, invalid = [], set(), 0
    for n, row in enumerate(rows, start=2):
        errors = check(row)
        if row["sample_id"] in seen:
            errors.append("sample_id: duplicate")
        seen.add(row["sample_id"])
        if errors:
            invalid += 1
            print(f"line {n}: " + "; ".join(errors))
        else:
            alarm = "ALARM" if float(row["value"]) > float(row["threshold"]) else "NORMAL"
            results.append({**row, "unit": UNITS[row["sensor"]], "alarm": alarm})
    alarms = sum(r["alarm"] == "ALARM" for r in results)
    print(f"records={len(rows)} valid={len(results)} invalid={invalid} alarms={alarms}")
    if invalid:
        print("REJECTED: no output written"); return 1
    if out:
        with open(out, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, FIELDS + ["unit", "alarm"])
            w.writeheader(); w.writerows(results)
    print("PASSED"); return 0

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    sys.exit(main(*sys.argv[1:3]))
