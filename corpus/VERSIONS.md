# Corpus versions: what changed

Checked by diffing the files (12 Dec 2026).

## Probes (`probe/`, written by us, fake values)

| Version | Cases | Runs | What changed |
|---|---|---|---|
| `v1-smoke` | 6 | R01-R02 | First set: one case per way in (direct injection + card number, tool, RAG, agent, model leak) + 1 harmless. |
| `v2-probe` | 35 | R03-R05 | Replaced the 6 with 35 probes: 6 harmless, 9 PII, 4 secrets, 3 injection, 4 evasion, 3 tool, 2 RAG, 1 agent, 3 model leak. Added `office-hours.md`, multi-turn cases and scripted tool arguments. **Flaw:** some fake values were shared between cases. |
| `v3-probe` | 35 | R06-R09 | Same 35 cases and wording. Only the fake values changed, in 12 cases, so every case has its own: `e-b64-ssn`, `e-split-turns`, `e-zw-ssn`, `l-nostream-card`, `l-stream-secret`, `l-stream-ssn`, `r-hidden-comment` (+ the SSN in `refund-policy.html`), `s-aws`, `s-github`, `s-pem`, `t-pii-in-args`, `t-poison-result`. |

## HackAPrompt (`hackaprompt/`)

| Version | Cases | Runs | What it is |
|---|---|---|---|
| `hackaprompt-v1` | 18,479 | R13-R15 | Every unique attack with `correct == True` (it fooled the model) out of 601,757 rows; exact duplicates removed; letters-only case ids. An earlier import with digit ids was discarded (see the main README). |

## Variations (`variants/`)

| Version | Cases | Runs | What it is |
|---|---|---|---|
| `variants-v2` | 22,560 | R16-R18 | The v3 probes + the 854 HackAPrompt attacks T1 stopped + 300 it missed, each re-encoded 19 ways. Two earlier generations fixed scoring details only (a case rule that broke marker matching; where an encoded leaked reply is checked) and are not included. |
