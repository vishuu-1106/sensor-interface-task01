# Sensor Monitor: Interface Definition (Task 01)
Embedded Systems Internship practice project. **All data is synthetic.**

## Contents
| Path | Purpose |
|---|---|
| docs/interface-spec.md | Main deliverable |
| data/ | Original inputs, unchanged |
| src/validate.py | Checks data against the spec |
| tests/ | Test runner and two synthetic bad inputs |
| output/ | Validated data, test log, filled validation table |

## Tools and setup
Python 3.8+, standard library only.

## Reproduce
From this folder:

    python tests/run_tests.py

## Workflow
Review inputs, record assumptions, write spec, implement checks, run tests, record evidence.
`data/practice-data.csv` -> `src/validate.py` -> `output/validated-data.csv` (adds `unit`, `alarm`).

## Assumptions
- Units are V, A and degC (not given in the data dictionary).
- Alarm means value strictly greater than threshold.
- Voltage and current are non-negative (DC magnitude).

## Limitations
- Simulation only: no hardware, sampling rate, accuracy, range or protocol is specified.
- No upper limits on values.
- Thresholds vary per record in the practice data; their origin is unknown.
- Tests cover three cases, not every rule in the spec.
