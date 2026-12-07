"""Paced runner: sends the sealed prompts through one rate-limited queue. Changes nothing in prompts, cells or scoring.

Adaption allows 50 requests per calendar minute and also caps work in progress (documented in the author's earlier
tam2.py). Sending from several processes at once produced 429s and timeouts on 6 Dec; those are failures of our own
sending rate, not model results. This runner:
  - moves earlier rows whose error is RateLimitError or APITimeoutError out of kayit.jsonl into
    kayit_altyapi_hatalari.jsonl (kept, not deleted), so that those calls are issued again;
  - wraps the client so that every call passes one pacer (evenly spaced) and one gate (calls in flight), with the SDK's
    own silent retries switched off; a 429 or timeout is retried up to 6 times, any other error is recorded as before.

    python -P kod/esleme/tempolu.py <yapi2.py arguments...>      e.g.  kos <kontroller> <yollar_v2> <out> <model> A --onay
"""
from __future__ import annotations

import json
import pathlib
import sys
import threading
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
sys.path.insert(0, r"C:\Users\user\SWARMAI\veri_korsani\simpleqa_verified\kod")
import adaption_istemci  # noqa: E402

INFRA = ("RateLimitError", "APITimeoutError", "APIConnectionError")
PER_MIN, IN_FLIGHT, TRIES = 40, 4, 6


class Pacer:
    def __init__(self, per_min: int):
        self.gap, self.lock, self.next = 60.0 / per_min, threading.Lock(), 0.0

    def acquire(self) -> None:
        with self.lock:
            now = time.time()
            t = max(now, self.next)
            self.next = t + self.gap
        if t > now:
            time.sleep(t - now)

    def pause(self, sec: float) -> None:
        with self.lock:
            self.next = max(self.next, time.time() + sec)


class Paced:
    """Looks like client.responses for the one method the run functions use."""

    def __init__(self, client):
        self.client, self.pacer, self.sem = client, Pacer(PER_MIN), threading.Semaphore(IN_FLIGHT)
        self.responses = self
        self.stats = {"calls": 0, "retried": 0}

    def create(self, **kw):
        last = None
        for attempt in range(TRIES):
            with self.sem:
                self.pacer.acquire()
                try:
                    r = self.client.responses.create(**kw)
                    self.stats["calls"] += 1
                    return r
                except Exception as e:
                    last = e
                    if type(e).__name__ not in INFRA:
                        raise
                    self.stats["retried"] += 1
                    self.pacer.pause(20 if type(e).__name__ == "RateLimitError" else 5)
        raise last


def set_aside(out_dir: str, model: str) -> None:
    log = pathlib.Path(out_dir) / model / "kayit.jsonl"
    if not log.exists():
        return
    rows = [json.loads(l) for l in log.read_text(encoding="utf-8").splitlines() if l.strip()]
    bad = [r for r in rows if r.get("error") and str(r["error"]).split(":")[0] in INFRA]
    if not bad:
        return
    with (log.parent / "kayit_altyapi_hatalari.jsonl").open("a", encoding="utf-8") as f:
        for r in bad:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    log.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows if r not in bad), encoding="utf-8")
    print(f"{model}: {len(bad)} altyapı hatası satırı kenara alındı; {len(rows) - len(bad)} satır kaldı")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    args = sys.argv[1:]
    cmd = args[0]
    out_dir, model = (args[3], args[4])
    set_aside(out_dir, model)
    real = adaption_istemci.istemci
    paced = {}

    def istemci():
        if "c" not in paced:
            paced["c"] = Paced(real().with_options(max_retries=0, timeout=600))
        return paced["c"]

    adaption_istemci.istemci = istemci
    import yapi2  # noqa: E402  (sets the cell list and the step-A prompt)
    import yapi  # noqa: E402
    import yoklama  # noqa: E402
    if "--k" in args:
        yoklama.CELLS = yapi2.CELLS_K
    if "--ilk4" in args:                      # the probe's original four cells (first-version probe logs)
        yoklama.CELLS = [("N", 1), ("N", 2), ("S", 1), ("T", 1)]
    if "--onay" not in args:
        sys.exit("Koşu için --onay gerekir.")
    if cmd == "kos":
        yapi.run(args[1], args[2], out_dir, model, args[5])
    elif cmd == "duz":
        yoklama.run(args[1], args[2], out_dir, model)
    if paced:
        print("tempolu:", paced["c"].stats)
