#!/usr/bin/env python3
"""Prompt ledger and copy checker for AI short-video creators."""
import argparse, json, random
from pathlib import Path

def check_copy(text):
    tags = [w for w in text.split() if w.startswith("#")]
    body = text.split("#")[0].strip()
    return {"body_chars": len(body), "tags": len(tags), "ok": len(body) <= 20 and len(tags) == 4}

def draw(prompts_file, ledger_file):
    prompts = json.loads(Path(prompts_file).read_text())
    used = set(json.loads(Path(ledger_file).read_text())) if Path(ledger_file).exists() else set()
    fresh = [p for p in prompts if p["id"] not in used]
    if not fresh:
        return None
    pick = random.choice(fresh)
    used.add(pick["id"])
    Path(ledger_file).write_text(json.dumps(sorted(used), ensure_ascii=False, indent=2))
    return pick

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check"); c.add_argument("text")
    d = sub.add_parser("draw"); d.add_argument("prompts"); d.add_argument("--ledger", default="used.json")
    a = ap.parse_args()
    print(json.dumps(check_copy(a.text) if a.cmd == "check" else draw(a.prompts, a.ledger), ensure_ascii=False))
