"""Sensitivity analysis of the Bonus-B rules on SYNTHETIC seeded clips (not group data).

    python submission/bonus/evaluation/eval_sensitivity.py --out submission/bonus/results/sensitivity --stress 200 --seed 21

Same seeded clips and the same injected-defect truth as eval_temporal.py. Additionally every legitimate "double blink"
whose re-opening is 1..3 frames long is recorded as AMBIGUOUS (the one judgement call the data cannot settle).
Each configuration (gap_tol x max_flicker) is scored under three assumptions about the ambiguous intervals:
  A  re-opening <=3 frames is a LEGIT label  -> flags there are FP
  B  re-opening <=3 frames is an ERROR       -> flags there are TP, un-flagged ones are FN
  C  ambiguous intervals are excluded from scoring (flags there are neither TP nor FP)
No threshold is tuned: all configurations are reported side by side. Workload = flags per 100 clips.
"""
from __future__ import annotations

import argparse
import json
import random
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(REPO), str(REPO / "tests"), str(Path(__file__).parent)]

from helpers import CFG, write_manifest, write_video  # noqa: E402
from synthetic_cases import F, G, inject, random_clip  # noqa: E402
from eval_temporal import prf  # noqa: E402
from dms_lab.normalize import run_normalize  # noqa: E402
from dms_lab.student_extensions import ExtensionContext  # noqa: E402
from dms_lab.student_extensions.run import _read  # noqa: E402
from submission.bonus.temporal_checker import TemporalExtension  # noqa: E402


def ov(a, b):
    return a[0] <= b[1] and b[0] <= a[1]


def build(n_clips, seed, dbl_gap_min):
    rng = random.Random(seed)
    out = []
    td = tempfile.mkdtemp()
    for k in range(n_clips):
        amb: list = []
        seq, exp = random_clip(rng, dbl_gap_min=dbl_gap_min, amb=amb)
        seq, exp, mode = inject(rng, seq, exp)
        tmp = Path(td) / f"c{k}"
        man = write_manifest(tmp / "man", {"c1": len(seq)})
        write_video(tmp / "exp", "c1", seq)
        run_normalize(tmp / "exp", tmp / "work", CFG, manifest_dir=man)
        w = tmp / "work"
        ctx = ExtensionContext(w, CFG, _read(w / "states.csv"), [], [], _read(w / "events.csv"))
        out.append({"ctx": ctx, "exp": [tuple(e) for e in exp], "amb": amb, "mode": mode})
    return out


def score(clips, tol, mf, assumption):
    ext = TemporalExtension(max_flicker=mf, gap_tol=tol)
    tp = fp = fn = flags = dup = 0
    per_rule = {}
    for c in clips:
        iss = ext.run(c["ctx"])
        pred = [(i.rule_id, i.field, int(i.source_frame_start), int(i.source_frame_end)) for i in iss]
        flags += len(pred)
        dup += sum(1 for i, p in enumerate(pred) for q in pred[i + 1:] if ov(p[2:], q[2:]))
        exp = list(c["exp"])
        amb_spans = [(a[0], a[1]) for a in c["amb"]]
        left = list(exp)
        amb_hit = set()
        for p in pred:
            hit = next((e for e in left if e[0] == p[0] and e[1] == p[1] and ov(p[2:], e[2:])), None)
            r = per_rule.setdefault(p[0], [0, 0, 0])
            if hit:
                left.remove(hit); tp += 1; r[0] += 1
                continue
            j = next((k for k, s in enumerate(amb_spans) if ov(p[2:], s)), None)
            if j is not None:
                if assumption == "A": fp += 1; r[1] += 1
                elif assumption == "B": tp += 1; r[0] += 1; amb_hit.add(j)
                # C: ignored
            else:
                fp += 1; r[1] += 1
        fn += len(left); 
        for r_, e in ((None, x) for x in left):
            pass
        if assumption == "B":
            fn += sum(1 for j in range(len(amb_spans)) if j not in amb_hit)
    return {**prf(tp, fp, fn), "flags": flags, "flags_per_100_clips": round(100 * flags / max(1, len(clips)), 1), "overlapping_flag_pairs": dup,
            "by_rule_TP_FP": {k: v[:2] for k, v in per_rule.items()}}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--stress", type=int, default=200)
    ap.add_argument("--seed", type=int, default=21)
    a = ap.parse_args(argv)
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    res = {"scope": "SYNTHETIC seeded clips; not group data", "clips": a.stress, "seed": a.seed, "sets": {}}
    lines = ["# Sensitivity analysis (SYNTHETIC, not group data)", "", f"{a.stress} seeded clips per set, seed {a.seed}. Flag-level scoring. "
             "A/B/C = assumption about re-openings of 1-3 frames between two legit blinks (see script docstring).", ""]
    for gmin in (1, 4):
        clips = build(a.stress, a.seed, gmin)
        n_amb = sum(len(c["amb"]) for c in clips); n_inj = sum(len(c["exp"]) for c in clips)
        res["sets"][f"dbl_gap_min={gmin}"] = {"injected_defects": n_inj, "ambiguous_double_blinks": n_amb, "rows": []}
        lines += [f"## Set dbl_gap_min={gmin}: {n_inj} injected defects, {n_amb} ambiguous 1-3 frame re-openings", "",
                  "| gap_tol | max_flicker | assumption | TP | FP | FN | Precision | Recall | F1 | flags/100 clips | overlapping pairs |", "|--:|--:|:-:|--:|--:|--:|--:|--:|--:|--:|--:|"]
        f = lambda v: "N/A" if v is None else f"{v:.3f}"
        for tol in (0, 1, 2, 3):
            for mf in (1, 2):
                for asm in ("A", "B", "C"):
                    s = score(clips, tol, mf, asm)
                    res["sets"][f"dbl_gap_min={gmin}"]["rows"].append({"gap_tol": tol, "max_flicker": mf, "assumption": asm, **s})
                    lines.append(f"| {tol} | {mf} | {asm} | {s['TP']} | {s['FP']} | {s['FN']} | {f(s['precision'])} | {f(s['recall'])} | {f(s['f1'])} | {s['flags_per_100_clips']} | {s['overlapping_flag_pairs']} |")
        lines.append("")
    (out / "sensitivity.json").write_text(json.dumps(res, indent=2), encoding="utf-8")
    (out / "sensitivity.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines[:30]))


if __name__ == "__main__":
    main()
