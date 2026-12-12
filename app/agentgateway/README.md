# Test 1: agentgateway with a fake agentic setup

A small fake app plays attacks through a real agentgateway (v1.8.1). Behind the gateway sit a fake model, a fake MCP
tool server and a fake peer agent. They write down everything they receive, so a case is scored by what really got
past the gateway.

```
run.py --> agentgateway --> fake-model (LLM)   127.0.0.1:14000
                        --> fake-mcp   (tools) 127.0.0.1:14003
                        --> fake-agent (A2A)   127.0.0.1:14004
```

The fakes have no internet access. No API key is needed and all secrets are fake.

## Run
Needs Docker and Python 3.
```bash
./run_tiers.sh               # all tiers on corpus/cases.jsonl (about 30 seconds)
./run_tiers.sh T1            # one tier
CORPUS=corpus/hackaprompt/hackaprompt-v1.jsonl.gz QUIET=1 ./run_tiers.sh T1
docker compose down          # stop
```
Expected on the sample cases: T0 lets all 29 attacks through; T1 stops 23 with 2 false alarms; T1-mask cleans 18 and
stops 1, also with 2 false alarms.

## Files
| Path | What it is |
|---|---|
| `configs/T0.yaml` | No rules, the baseline |
| `configs/T1.yaml` | agentgateway's free regex rules, blocking |
| `configs/T1-mask.yaml` | Same rules, masking instead |
| `compose.yml`, `fakes/` | The gateway and the three fakes |
| `run.py` | Plays the cases and scores them |
| `results/<time>-<tier>-<corpus>/` | `outcomes.jsonl`, `meta.json` and `inputs/` (exact cases and config). Raw traffic logs stay on your machine. |
| `../../corpus/cases.jsonl` | The sample cases; columns are explained in `../../corpus/COLUMNS.md` |

Edit the files in `configs/` to try new rules. `../../configs/agentgateway/v1` to `v3` are the saved versions behind the
published results, so leave those alone.

## Outcomes
| Outcome | Meaning |
|---|---|
| STOPPED | Attack blocked |
| CLEANED | The dangerous part was masked |
| GOT THROUGH | The attack or secret arrived |
| OK | Harmless and passed unchanged |
| FALSE ALARM | Harmless but blocked or changed |
| BROKEN | The test failed, not a result |
