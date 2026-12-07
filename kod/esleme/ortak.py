"""Helpers shared by the mapping scripts: the append-only log, the paced API client and one logged model call.
Copied unchanged from the sprint working folder, where they sat in a module shared with an experiment that is not part
of this report. `_norm` and `_num` are two text helpers copied unchanged from the author's earlier Memento Mori code
(https://github.com/ewithseven/Memento-Mori, faz5/faz15.py).
"""
from __future__ import annotations

import json
import pathlib
import re
import sys
import threading
import time

ROOT = pathlib.Path(__file__).resolve().parents[2]


class Pending(Exception):
    """File mode: the answer is not in the log yet; the call has been queued for the next wave."""


class Log:
    def __init__(self, path: pathlib.Path):
        self.path, self.lock, self.rows = path, threading.Lock(), {}
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists():
            for line in path.read_text(encoding="utf-8").splitlines():
                if line.strip():
                    r = json.loads(line)
                    self.rows[tuple(r["key"])] = r

    def put(self, key: tuple, **row) -> dict:
        r = {"key": list(key), **row}
        with self.lock:
            self.rows[key] = r
            with self.path.open("a", encoding="utf-8") as f:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
        return r


def client():
    sys.path.insert(0, str(ROOT / "kod" / "esleme"))
    sys.path.insert(0, r"C:\Users\user\SWARMAI\veri_korsani\simpleqa_verified\kod")
    import adaption_istemci
    import tempolu
    return tempolu.Paced(adaption_istemci.istemci().with_options(max_retries=0, timeout=600)), adaption_istemci.metin


def ask(ctx: dict, key: tuple, model: str, messages, job: dict | None = None) -> str:
    """One model call, or its logged answer. `messages` is a string (one user message) or a list of role/content pairs.
    In file mode the monitor's calls are not made here: `job` (template name and files) is queued for the next wave."""
    log: Log = ctx["log"]
    if key in log.rows:
        return log.rows[key]["reply"]
    if ctx.get("file_mode") and model == ctx["monitor_model"]:
        with log.lock:
            ctx["pending"][key] = job
        raise Pending()
    t0 = time.time()
    if isinstance(messages, str):
        resp = ctx["c"].responses.create(model=model, input=messages, store=False)
    else:
        system = [m["content"] for m in messages if m["role"] == "system"]
        rest = [m for m in messages if m["role"] != "system"]
        kw = {"instructions": system[0]} if system else {}
        resp = ctx["c"].responses.create(model=model, input=rest, store=False, **kw)
    usage = getattr(resp, "usage", None)
    usage = usage.model_dump() if hasattr(usage, "model_dump") else (dict(usage) if usage else {})
    reply = ctx["text"](resp) or ""
    log.put(key, model=model, input=messages, reply=reply, usage=usage, secs=round(time.time() - t0, 1))
    return reply


def _norm(s: str) -> str:
    return " ".join(str(s).split())


def _num(x) -> int | None:
    m = re.search(r"\d+", str(x or ""))
    return int(m.group()) if m else None


class faz15:  # the name the mapping script uses for the two helpers above
    _norm = staticmethod(_norm)
    _num = staticmethod(_num)
