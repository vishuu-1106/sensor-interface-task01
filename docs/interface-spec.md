# Virtual Sensor Interface Specification (v1.0)

**Project:** Simulated Sensor Monitor (fictional practice case, synthetic data)

## 1. Scope
Defines the record a virtual sensor hands to the monitor. It is a data (file) interface, not an electrical or bus interface.

## 2. Transport
UTF-8 CSV, comma separated, one header row in the order below, one reading per row.

## 3. Fields (all required)
| Field | Type | Unit | Rule |
|---|---|---|---|
| sample_id | string | none | `SAMPLE-NNNN`, unique within a file |
| timestamp | string | UTC | `YYYY-MM-DDTHH:MM:SSZ` |
| sensor | enum | none | `voltage`, `current`, `temperature` |
| value | finite number | by sensor | >= 0 for voltage and current |
| threshold | finite number | same as value | alarm limit for that record |
| status | enum | none | `open`, `pending`, `closed` |

## 4. Units (assumed: the supplied data dictionary does not define them)
| Sensor | Unit | Symbol in output |
|---|---|---|
| voltage | volt | V |
| current | ampere | A |
| temperature | degree Celsius | degC |

## 5. Behaviour
- `alarm` = `ALARM` if value > threshold, otherwise `NORMAL` (equal is NORMAL).
- `status` is passed through. Its workflow meaning is not defined, so it does not affect `alarm`.
- Missing values are reported, never filled in.
- If any record is invalid, the whole file is rejected and no output is written.

## 6. Output
The six input fields unchanged, plus `unit` and `alarm`.

## 7. Error messages
`line N: field: reason`. Exit code 0 = passed, 1 = rejected.
