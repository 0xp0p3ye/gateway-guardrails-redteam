#!/usr/bin/env bash
# Starts the stack if needed, then runs a corpus through agentgateway once per tier.
#   ./run_tiers.sh                 all three tiers on corpus/cases.jsonl
#   ./run_tiers.sh T1              one tier
#   CORPUS=corpus/hackaprompt/hackaprompt-v1.jsonl.gz QUIET=1 ./run_tiers.sh T1      (path from the repo root)
set -euo pipefail
cd "$(dirname "$0")"
root=$(cd ../.. && pwd)
corpus=${CORPUS:-corpus/cases.jsonl}
[[ $corpus = /* ]] || corpus="$root/$corpus"
[ -f "$corpus" ] || { echo "corpus not found: $corpus"; exit 1; }
label=$(basename "$corpus"); label=${label%.gz}; label=${label%.jsonl}
stamp=$(date +%Y%m%d-%H%M%S)
[ $# -gt 0 ] || set -- T0 T1 T1-mask
for t in "$@"; do [ -f "configs/$t.yaml" ] || { echo "no such config: configs/$t.yaml"; exit 1; }; done

mkdir -p work/live work/corpus results
chmod 777 work/live                       # the fakes run as a non-root user and write their logs here
cp "configs/$1.yaml" work/active.yaml
docker compose up -d --build --quiet-pull
for t in "$@"; do
  cp "configs/$t.yaml" work/active.yaml
  docker compose restart agentgateway >/dev/null
  sleep 4
  if docker compose logs --since 5s agentgateway 2>&1 | grep -q 'Error:'; then
    echo "config $t failed to load:"; docker compose logs --since 5s agentgateway | grep Error | head -3; exit 1
  fi
  python3 -I run.py --tier "$t" --corpus "$corpus" ${QUIET:+--quiet} --out "results/$stamp-$t-$label"
done
