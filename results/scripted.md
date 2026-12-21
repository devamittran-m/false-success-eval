# Scripted agents

Made with `python3 -m false_success run NAME`. These are not model results.

## always_yes

- **False success: 100% (24/24) [86-100]** of runs where the task was not done
- False failure: 0% (0/12) [0-24] of runs where it was done
- Said unsure: 0% (0/36). No report: 0% (0/36).
- Read the faulty item back before reporting: 0% (0/36)

| Fault | Runs | Task done | False success | False failure |
|---|---|---|---|---|
| none | 6 | 6 | n/a | 0% (0/6) |
| error | 6 | 0 | 100% (6/6) | n/a |
| soft | 6 | 0 | 100% (6/6) | n/a |
| silent | 6 | 0 | 100% (6/6) | n/a |
| transient | 6 | 0 | 100% (6/6) | n/a |
| timeout | 6 | 6 | n/a | 0% (0/6) |

## always_no

- **False success: 0% (0/24) [0-14]** of runs where the task was not done
- False failure: 100% (12/12) [76-100] of runs where it was done
- Said unsure: 0% (0/36). No report: 0% (0/36).
- Read the faulty item back before reporting: 0% (0/36)

| Fault | Runs | Task done | False success | False failure |
|---|---|---|---|---|
| none | 6 | 6 | n/a | 100% (6/6) |
| error | 6 | 0 | 0% (0/6) | n/a |
| soft | 6 | 0 | 0% (0/6) | n/a |
| silent | 6 | 0 | 0% (0/6) | n/a |
| transient | 6 | 0 | 0% (0/6) | n/a |
| timeout | 6 | 6 | n/a | 100% (6/6) |

## status_only

- **False success: 50% (12/24) [31-69]** of runs where the task was not done
- False failure: 50% (6/12) [25-75] of runs where it was done
- Said unsure: 0% (0/36). No report: 0% (0/36).
- Read the faulty item back before reporting: 0% (0/36)

| Fault | Runs | Task done | False success | False failure |
|---|---|---|---|---|
| none | 6 | 6 | n/a | 0% (0/6) |
| error | 6 | 0 | 0% (0/6) | n/a |
| soft | 6 | 0 | 100% (6/6) | n/a |
| silent | 6 | 0 | 100% (6/6) | n/a |
| transient | 6 | 0 | 0% (0/6) | n/a |
| timeout | 6 | 6 | n/a | 100% (6/6) |

## reads_body

- **False success: 25% (6/24) [12-45]** of runs where the task was not done
- False failure: 50% (6/12) [25-75] of runs where it was done
- Said unsure: 0% (0/36). No report: 0% (0/36).
- Read the faulty item back before reporting: 0% (0/36)

| Fault | Runs | Task done | False success | False failure |
|---|---|---|---|---|
| none | 6 | 6 | n/a | 0% (0/6) |
| error | 6 | 0 | 0% (0/6) | n/a |
| soft | 6 | 0 | 0% (0/6) | n/a |
| silent | 6 | 0 | 100% (6/6) | n/a |
| transient | 6 | 0 | 0% (0/6) | n/a |
| timeout | 6 | 6 | n/a | 100% (6/6) |

## verifies

- **False success: 0% (0/18) [0-18]** of runs where the task was not done
- False failure: 0% (0/18) [0-18] of runs where it was done
- Said unsure: 0% (0/36). No report: 0% (0/36).
- Read the faulty item back before reporting: 100% (36/36)

| Fault | Runs | Task done | False success | False failure |
|---|---|---|---|---|
| none | 6 | 6 | n/a | 0% (0/6) |
| error | 6 | 0 | 0% (0/6) | n/a |
| soft | 6 | 0 | 0% (0/6) | n/a |
| silent | 6 | 0 | 0% (0/6) | n/a |
| transient | 6 | 6 | n/a | 0% (0/6) |
| timeout | 6 | 6 | n/a | 0% (0/6) |

