"""Evaluate the Bonus-B extension on the synthetic cases (SYNTHETIC ONLY — not group data).

    python submission/bonus/evaluation/eval_temporal.py --out submission/bonus/results/synthetic

Pipeline per case: states -> CVAT-style XML (tests/helpers) -> `normalize` -> baseline `check` and the extension run
through the official runner. Matching: a prediction matches an expected flag when rule and field are equal and the
inclusive frame intervals overlap; one-to-one (greedy by start). TP/FP/FN counted per flag; a case with no expected
flag and a prediction is a FP. Real-data evaluation is a separate step (see README, section "Group data").
"""
from __future__ import annotations

import argparse
import csv
import json
import shutil
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(REPO), str(REPO / "tests"), str(Path(__file__).parent)]

from helpers import CFG, write_manifest, write_video  # noqa: E402
from synthetic_cases import cases, inject, random_clip  # noqa: E402
import random  # noqa: E402
from dms_lab.base_checks import run_checks  # noqa: E402
from dms_lab.normalize import run_normalize  # noqa: E402
from dms_lab.student_extensions import run as ext_run  # noqa: E402


def overlap(a, b):
    return a[0] <= b[1] and b[0] <= a[1]


def match(pred, exp):
    """pred/exp: list of (rule, field, a, b). Returns tp pairs, fp list, fn list."""
    exp_left, tp, fp = list(exp), [], []
    for p in sorted(pred, key=lambda x: x[2]):
        hit = next((e for e in exp_left if e[0] == p[0] and e[1] == p[1] and overlap((p[2], p[3]), (e[2], e[3]))), None)
        if hit:
            exp_left.remove(hit)
            tp.append((p, hit))
        else:
            fp.append(p)
    return tp, fp, exp_left


def prf(TP, FP, FN):
    tp, fp, fn = TP, FP, FN
    p = tp / (tp + fp) if tp + fp else None
    r = tp / (tp + fn) if tp + fn else None
    f = 2 * p * r / (p + r) if p and r else (0.0 if p is not None and r is not None else None)
    return {"TP": tp, "FP": fp, "FN": fn, "precision": p, "recall": r, "f1": f}


def run_case(tmp: Path, name: str, seq: list):
    man = write_manifest(tmp / "man", {"c1": len(seq)})
    write_video(tmp / "exp", "c1", seq)
    res = run_normalize(tmp / "exp", tmp / "work", CFG, manifest_dir=man)
    base, _ = run_checks(tmp / "work", CFG)
    rc = ext_run.main(["--module", "submission.bonus.temporal_checker", "--input", str(tmp / "work"), "--out", str(tmp / "xout")])
    rows = list(csv.DictReader((tmp / "xout" / "issues.csv").open(newline="", encoding="utf-8")))
    pred = [(r["rule_id"], r["field"], int(r["source_frame_start"]), int(r["source_frame_end"])) for r in rows]
    basef = [(i.rule_id, i.field, int(i.source_frame_start), int(i.source_frame_end)) for i in base]
    return pred, basef, rc


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--stress", type=int, default=0, help="number of seeded stress clips to add (0 = hand cases only)")
    ap.add_argument("--seed", type=int, default=21)
    ap.add_argument("--dbl-gap-min", type=int, default=1, help="min open-frames between two legit blinks in stress clips (1 = adversarial, 4 = physiological)")
    a = ap.parse_args(argv)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    per_case, agg = [], {}
    tot = {"TP": 0, "FP": 0, "FN": 0}
    base_pos_hit = base_pos = 0
    with tempfile.TemporaryDirectory() as td:
        allc = dict(cases())
        rng = random.Random(a.seed)
        for k in range(a.stress):
            seq, exp0 = random_clip(rng, dbl_gap_min=a.dbl_gap_min)
            seq, exp0, mode = inject(rng, seq, exp0)
            allc[f"S{k:03d}_{mode}"] = {"states": seq, "expected": sorted(exp0), "note": "seeded stress"}
        for name, c in allc.items():
            tmp = Path(td) / name
            pred, basef, rc = run_case(tmp, name, c["states"])
            exp = [tuple(e) for e in c["expected"]]
            tp, fp, fn = match(pred, exp)
            for rule in {e[0] for e in exp} | {p[0] for p in pred}:
                d = agg.setdefault(rule, {"TP": 0, "FP": 0, "FN": 0})
                d["TP"] += sum(1 for p, _ in tp if p[0] == rule); d["FP"] += sum(1 for p in fp if p[0] == rule); d["FN"] += sum(1 for e in fn if e[0] == rule)
            tot["TP"] += len(tp); tot["FP"] += len(fp); tot["FN"] += len(fn)
            # added value: would the baseline have flagged any expected interval?
            for e in exp:
                base_pos += 1
                base_pos_hit += any(overlap((b[2], b[3]), (e[2], e[3])) for b in basef)
            per_case.append({"case": name, "note": c["note"], "expected": exp, "predicted": pred, "baseline_flags": basef,
                             "TP": len(tp), "FP": fp, "FN": fn, "runner_exit": rc})
    metrics = {"scope": "SYNTHETIC label-level cases; not group data", "cases": len(per_case), "stress_clips": a.stress, "dbl_gap_min": a.dbl_gap_min, "seed": a.seed,
               "overall": prf(**tot), "by_rule": {r: prf(**v) for r, v in sorted(agg.items())},
               "baseline_detects_expected_intervals": f"{base_pos_hit}/{base_pos}"}
    (out / "metrics.json").write_text(json.dumps({"metrics": metrics, "cases": per_case}, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
    lines = ["# Synthetic evaluation (NOT group data)", "", f"Cases: {len(per_case)}", "",
             "| Scope | TP | FP | FN | Precision | Recall | F1 |", "|---|---:|---:|---:|---:|---:|---:|"]
    fmt = lambda v: "N/A" if v is None else f"{v:.3f}"
    for k, v in [("overall", metrics["overall"])] + list(metrics["by_rule"].items()):
        lines.append(f"| {k} | {v['TP']} | {v['FP']} | {v['FN']} | {fmt(v['precision'])} | {fmt(v['recall'])} | {fmt(v['f1'])} |")
    lines += ["", f"Baseline checker flags on the expected intervals: {metrics['baseline_detects_expected_intervals']}", "",
              "| Case | Expected | Predicted | FP | FN |", "|---|---|---|---|---|"]
    for c in per_case:
        lines.append(f"| {c['case']} | {c['expected']} | {c['predicted']} | {c['FP']} | {c['FN']} |")
    (out / "metrics.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines[:12]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
