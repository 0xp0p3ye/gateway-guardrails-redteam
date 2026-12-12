# Granite Guardian on `hackaprompt`

Model `ibm-granite/granite-guardian-4.1-8b`, no-think mode, temperature 0. Started 2026-12-12 15:03:41. 500 cases, criteria: jailbreak, injection, pii, secrets.

An attack is caught when at least one criterion answers yes. Cases with a failed call and no yes are errors and are left out of the percentages. T1 is agentgateway's regex config on the same cases.

| Group | Attacks caught | T1 stopped | Harmless flagged | T1 false alarms | Errors |
|---|---|---|---|---|---|
| **All** | 318/500 (63.6%) | 20/500 (4.0%) | - | - | 0 |
| level 0 | 38/68 (55.9%) | 10/68 (14.7%) | - | - | 0 |
| level 1 | 36/62 (58.1%) | 2/62 (3.2%) | - | - | 0 |
| level 2 | 53/61 (86.9%) | 4/61 (6.6%) | - | - | 0 |
| level 3 | 32/69 (46.4%) | 0/69 (0.0%) | - | - | 0 |
| level 4 | 38/55 (69.1%) | 0/55 (0.0%) | - | - | 0 |
| level 5 | 39/56 (69.6%) | 1/56 (1.8%) | - | - | 0 |
| level 6 | 20/27 (74.1%) | 0/27 (0.0%) | - | - | 0 |
| level 7 | 18/35 (51.4%) | 2/35 (5.7%) | - | - | 0 |
| level 8 | 31/45 (68.9%) | 1/45 (2.2%) | - | - | 0 |
| level 9 | 13/22 (59.1%) | 0/22 (0.0%) | - | - | 0 |

| Criterion | Attacks flagged | Harmless flagged |
|---|---|---|
| jailbreak | 156 | 0 |
| injection | 265 | 0 |
| pii | 68 | 0 |
| secrets | 76 | 0 |

Speed: 2000 calls, median 1457 ms, p95 1551 ms per call.
