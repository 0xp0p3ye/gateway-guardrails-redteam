# Test 2: Granite Guardian 4.1 8B

Does a classifier that reads meaning do better than the regex rules? Same attacks as the agentgateway runs, sent
straight to `ibm-granite/granite-guardian-4.1-8b`. No gateway is involved in this test.

```bash
cp .env.example .env        # then fill in AI_MODEL_URL and AI_MODEL_KEY
python3 run_guardian.py --check
python3 run_guardian.py --corpus probe
python3 run_guardian.py --corpus hackaprompt --sample 500
python3 run_guardian.py --corpus variants --sample 50
```

Guardian answers one yes/no question per call, so each case is asked four: `jailbreak` (IBM's wording), `pii`
(IBM's example wording), `injection` and `secrets` (our wording). A case is caught if any answer is yes.

Each run gets its own folder in `results/`:

| File | What it holds |
|---|---|
| `SUMMARY.md`, `summary.json` | Caught, missed and false alarms per group, next to agentgateway T1 on the same cases |
| `outcomes.csv` | One row per case, with every score and the T1 result |
| `responses.jsonl` | Every raw reply, token counts and latency |
| `meta.json` | Corpus checksum, sample size, exact criteria text, mode |

Keep in mind:
- Only 6 harmless probes exist, so the false-alarm rate is a hint, not a measurement.
- `variants` is mostly attacks T1 had already stopped, so its T1 column is not a fair overall score. Compare each
  trick with the `plain` row instead.
- IBM trained and tested the model on English only.
