#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Structural checker for cnet-protocol (definition layer).

Boundary: this checker verifies anchor reachability to the repo's own canonical
files, structure, version consistency and human signature on direction-layer
rows. It does NOT verify mathematical or physical truth (same boundary as
math-ledger Article 10). A green checker means "correctly anchored and
registered", never "correct definition".

Fuzz modes:
  --fuzz-unsigned     direction-layer row without signed_by must be rejected
  --fuzz-unreachable  quote absent from canonical source must be rejected
"""
import argparse
import glob
import json
import os
import re
import sys

KINDS = ("axiom", "symbol", "schema", "boundary", "covering")
DIRECTION = ("axiom", "boundary")
BEACON = "PROTO-0001"
FREEZE_DATE = "2026-12-05"
HEADER = "方向层——agent 只读；修改须人类签字＋主版本号"
VERSION_RE = re.compile(r"^\d+\.\d+\.\d+$")
SHA_RE = re.compile(r"^[0-9a-f]{40}$")


def fail(msg):
    print("CHECK REJECT: " + msg)
    sys.exit(1)


def load_rows(rows_dir):
    rows = {}
    for p in sorted(glob.glob(os.path.join(rows_dir, "*.json"))):
        r = json.load(open(p, encoding="utf-8"))
        rid = r.get("definition_id")
        if not rid:
            fail(p + ": definition_id missing")
        if rid != os.path.basename(p)[:-5]:
            fail(rid + ": filename != definition_id")
        if rid in rows:
            fail(rid + ": duplicate definition_id")
        rows[rid] = r
    return rows


def docs_gate(base):
    for name in ("SYMBOL-TABLE-v0.1.md", "AXIOM-BASE-v0.1.md"):
        p = os.path.join(base, "docs", name)
        if not os.path.exists(p):
            fail("canonical direction document missing: " + name)
        if HEADER not in open(p, encoding="utf-8").read():
            fail(name + " lacks direction-layer read-only header")
    sel = os.path.join(base, "docs", "SELECTION-PROTOCOL.md")
    if not os.path.exists(sel):
        fail("SELECTION-PROTOCOL.md missing")
    s = open(sel, encoding="utf-8").read()
    for k in ("S1", "S2", "S3", FREEZE_DATE):
        if k not in s:
            fail("selection criteria lack " + k)
    print("SCHEMA GATE: PASS cnet-protocol direction docs + pre-registered selection")


def row_gate(rid, r, base):
    if not rid.startswith("PROTO-") or not rid[6:].isdigit():
        fail(rid + ": requires PROTO-#### ids")
    slots = r.get("definition_slots") or {}
    kind = slots.get("kind")
    if kind not in KINDS:
        fail(rid + ": definition_slots.kind must be one of " + ",".join(KINDS))
    anchor = r.get("source_anchor") or {}
    for k in ("path", "commit", "quote"):
        if not anchor.get(k):
            fail(rid + ": source_anchor.%s missing" % k)
    if anchor["path"] not in ("docs/SYMBOL-TABLE-v0.1.md", "docs/AXIOM-BASE-v0.1.md"):
        fail(rid + ": source_anchor must point to this repo's canonical direction document")
    if not SHA_RE.match(str(anchor["commit"])):
        fail(rid + ": source_anchor.commit must be a 40-hex commit sha (self-anchor)")
    src = os.path.join(base, anchor["path"])
    if not os.path.exists(src):
        fail(rid + ": canonical source unreachable locally")
    if str(anchor["quote"]) not in open(src, encoding="utf-8").read():
        fail(rid + ": anchor quote not literal substring of canonical source")
    ver = str(r.get("protocol_version") or "")
    if not VERSION_RE.match(ver):
        fail(rid + ": protocol_version must be X.Y.Z")
    if kind in DIRECTION and not str(r.get("signed_by") or "").strip():
        fail(rid + ": direction-layer row requires signed_by (human signature)")
    shapes = r.get("refutation_shape")
    if not isinstance(shapes, list) or len(shapes) < 2:
        fail(rid + ": refutation_shape needs at least two branches")
    hist = r.get("history") or []
    if not hist or str(hist[0].get("event", "")) != "registered":
        fail(rid + ": first history event must be registered")


def scoreboard(rows):
    if not rows:
        fail("definitions/ is empty")
    if BEACON not in rows:
        fail("beacon row " + BEACON + " missing")
    counts = {}
    for rid, r in rows.items():
        k = r["definition_slots"]["kind"]
        counts[k] = counts.get(k, 0) + 1
        print("  %-12s %-10s %s" % (rid, k, r.get("protocol_version")))
    print("DEFINITION KINDS", json.dumps(counts, ensure_ascii=False, sort_keys=True))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    ap.add_argument("--fuzz-unsigned", action="store_true")
    ap.add_argument("--fuzz-unreachable", action="store_true")
    a = ap.parse_args()
    base = a.base
    docs_gate(base)
    rows = load_rows(os.path.join(base, "definitions"))
    if a.fuzz_unsigned:
        rows["PROTO-0003"]["signed_by"] = None
        print("FUZZ_UNSIGNED direction-layer row stripped of signature")
    if a.fuzz_unreachable:
        rows["PROTO-0001"]["source_anchor"]["quote"] = "NO_SUCH_LITERAL_SUBSTRING"
        print("FUZZ_UNREACHABLE quote replaced with unreachable literal")
    for rid, r in sorted(rows.items()):
        row_gate(rid, r, base)
    scoreboard(rows)
    print("CHECKER PROTOCOL v0.1 DONE (structure only; truth not verified)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
