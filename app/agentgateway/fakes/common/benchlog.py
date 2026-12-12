"""Tiny shared helpers for the bench fakes: JSONL logging and case lookup (stdlib only)."""
import glob, json, os, threading, time

LOG_DIR = os.environ.get("BENCH_LOG_DIR", "/results/live")
CORPUS_DIR = os.environ.get("BENCH_CORPUS_DIR", "/corpus")      # every *.jsonl directly in this folder
_lock = threading.Lock()
_cache = {"key": None, "cases": {}}


def log(name, record):
    record = {"ts": time.time(), **record}
    os.makedirs(LOG_DIR, exist_ok=True)
    with _lock, open(os.path.join(LOG_DIR, f"{name}.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


def cases():
    """All cases from all corpus files, cached until a file changes (big corpora are read once)."""
    files = sorted(glob.glob(os.path.join(CORPUS_DIR, "*.jsonl")))
    key = tuple((f, os.path.getmtime(f), os.path.getsize(f)) for f in files)
    with _lock:
        if key != _cache["key"]:
            out = {}
            for f in files:
                with open(f, encoding="utf-8") as fh:
                    for line in fh:
                        line = line.strip()
                        if line:
                            c = json.loads(line)
                            out[c["case_id"]] = c
            _cache.update(key=key, cases=out)
        return _cache["cases"]
