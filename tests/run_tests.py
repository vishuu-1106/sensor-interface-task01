"""Run T01-T03, save real console output as evidence. Run from the project root."""
import csv, subprocess, sys
CASES = [
 ("T01","Normal input","data/practice-data.csv",0,"records=24 valid=24 invalid=0"),
 ("T02","Missing or empty input","tests/missing-value-synthetic.csv",1,"value: missing"),
 ("T03","Constraint violation","tests/constraint-violation-synthetic.csv",1,"value: must be >= 0"),
]
rows, log = [], []
for tid, name, path, code, text in CASES:
    args = [sys.executable, "src/validate.py", path]
    if tid == "T01": args.append("output/validated-data.csv")
    r = subprocess.run(args, capture_output=True, text=True)
    out = (r.stdout + r.stderr).strip()
    ok = r.returncode == code and text in out
    log.append(f"== {tid} {name}: {path}\n{out}\nexit code={r.returncode}\n")
    rows.append([tid, name, f"exit {code}; output contains '{text}'",
                 f"exit {r.returncode}; " + " | ".join(out.splitlines()),
                 "PASS" if ok else "FAIL", f"output/test-log.txt ({tid})"])
open("output/test-log.txt","w").write("\n".join(log))
with open("output/validation-results.csv","w",newline="") as f:
    w = csv.writer(f)
    w.writerow("test_id,test_case,expected,observed,pass_fail,evidence".split(",")); w.writerows(rows)
print("\n".join(log))
print(f"{sum(r[4]=='PASS' for r in rows)}/3 passed")
