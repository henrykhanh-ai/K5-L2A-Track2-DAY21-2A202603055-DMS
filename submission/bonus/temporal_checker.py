"""Bonus B (Temporal) — read-only extension for ``python -m dms_lab.student_extensions.run``.

Two rules that the baseline checker (``dms_lab/base_checks.py``) does NOT emit:

* ``X_STATE_FLICKER``  — a 1..MAX_FLICKER-frame run of one definite value sandwiched between the SAME definite
  value on both sides (A A A B A A A) on ``eye`` / ``mouth`` / ``head`` / ``gaze``. Typical cause: a stray keyframe
  (guideline STUDENT_LAB.md §4.1: CVAT keeps a value until the next keyframe, so one stray keyframe = a jump).
* ``X_EVENT_GAP_SPLIT`` — two or more evidence runs (same field/value) separated by <= GAP_TOL observed frames,
  where the merged span meets the event threshold (§4.2) but at least one piece does not. Baseline sees only short
  evidence runs (event=false is then *valid*), so the 15/16-frame trap is silent there.

Read-only: never writes into ``ctx.work_dir``; deterministic; flags are review requests, severity ``review``.
Parameters are module constants so the evaluation can sweep them; defaults come from the guideline / lab.yaml.
"""
from __future__ import annotations

from collections import defaultdict

from dms_lab.base_checks import Ctx
from dms_lab.events import UNOBSERVABLE, evidence_runs
from dms_lab.report import Issue
from dms_lab.schema import event_defs
from dms_lab.timeutil import meets_threshold
from dms_lab.student_extensions import ExtensionContext

RULE_FLICKER = "X_STATE_FLICKER"
RULE_GAP_SPLIT = "X_EVENT_GAP_SPLIT"

FLICKER_FIELDS = ("eye", "mouth", "head", "gaze")
MAX_FLICKER = 2          # task statement: "nhãn nhảy 1–2 frame"; 3+ frames is a plausible real action (blink = 4 frames, §4.2)
DEFAULT_GAP_TOL = 3      # lab.yaml event_matching.boundary_tolerance_frames (B3 at CFR30)


def _dense(rows: list[dict]) -> list[dict | None]:
    """Per clip: index = task_frame; None = no track / missing frame (fail closed: never bridged)."""
    if not rows:
        return []
    by_tf = {int(r["task_frame"]): r for r in rows}
    hi = max(by_tf)
    return [by_tf[i] if i in by_tf and by_tf[i].get("visible_track") == "1" else None for i in range(hi + 1)]


def _definite(r: dict | None, field: str) -> bool:
    return r is not None and r.get(field) not in UNOBSERVABLE and r.get(field) not in (None, "", "__missing__")


class TemporalExtension:
    name = "bonus-b-temporal"
    rule_ids = (RULE_FLICKER, RULE_GAP_SPLIT)

    def __init__(self, max_flicker: int = MAX_FLICKER, gap_tol: int | None = None):
        self.max_flicker = max_flicker
        self.gap_tol = gap_tol

    # ------------------------------------------------------------------ helpers
    def _link(self, qc: Ctx | None, clip: str, tf: int) -> tuple[str, str]:
        if qc is None:
            return "", ""
        try:
            return qc.video_url(clip, tf)
        except Exception:  # traceability is best effort; never fail the check
            return "", ""

    def _mk(self, rule, qc, clip, dense, s, e, field, observed, expected) -> Issue:
        jid, url = self._link(qc, clip, s)
        kf = [i for i in range(max(0, s - 1), min(len(dense), e + 2)) if dense[i] is not None and dense[i].get("explicit") == "1"]
        return Issue(rule, "review", clip_id=clip,
                     source_frame_start=int(dense[s]["source_frame"]), source_frame_end=int(dense[e]["source_frame"]),
                     field=field, observed=observed, expected=expected,
                     evidence_ref=f"states.csv task_frame {s}..{e}; explicit keyframes near: {kf or 'none'}",
                     job_id=jid, review_url=url)

    # ------------------------------------------------------------------ main
    def run(self, ctx: ExtensionContext) -> list[Issue]:
        qc = None
        try:
            qc = Ctx(ctx.work_dir, ctx.cfg)
        except Exception:
            qc = None
        tol = self.gap_tol if self.gap_tol is not None else int(ctx.cfg.get("event_matching.boundary_tolerance_frames", DEFAULT_GAP_TOL))
        fps_num, fps_den = ctx.cfg.fps_num, ctx.cfg.fps_den
        by_clip: dict[str, list[dict]] = defaultdict(list)
        for r in ctx.states:
            by_clip[r["clip_id"]].append(r)
        evd = event_defs(ctx.cfg)
        issues: list[Issue] = []
        for clip in sorted(by_clip):
            dense = _dense(by_clip[clip])
            covered: set[tuple[str, int]] = set()      # (field, task_frame) already explained by a GAP_SPLIT flag
            # ---- X_EVENT_GAP_SPLIT
            for d in evd.values():
                ef, ev, attr, rule = d["evidence"]["field"], d["evidence"]["value"], d["attribute"], d["rule"]
                ers = evidence_runs(dense, ef, ev)
                n = len(dense)
                i = 0
                while i < len(ers):
                    j = i
                    while (j + 1 < len(ers) and 1 <= ers[j + 1][0] - ers[j][1] - 1 <= tol
                           and all(_definite(dense[f], ef) for f in range(ers[j][1] + 1, ers[j + 1][0]))):
                        j += 1
                    if j > i:
                        cl = ers[i:j + 1]
                        s, e = cl[0][0], cl[-1][1]
                        gaps = [f for a, b in zip(cl, cl[1:]) for f in range(a[1] + 1, b[0])]
                        eff = lambda a, b: meets_threshold(rule, b - a + 1, fps_num, fps_den) or a == 0 or b == n - 1
                        # baseline already reports the gap if the annotator set event=true across it
                        already = any(dense[f].get(attr) == "true" for f in gaps)
                        if meets_threshold(rule, e - s + 1, fps_num, fps_den) and not all(eff(a, b) for a, b in cl) and not already:
                            lens = "+".join(str(b - a + 1) for a, b in cl)
                            gv = sorted({dense[f][ef] for f in gaps})
                            issues.append(self._mk(
                                RULE_GAP_SPLIT, qc, clip, dense, s, e, attr,
                                f"{ef}={ev} runs {lens} frames split by {len(gaps)} frame(s) {ef}={gv}; merged {e - s + 1} frames "
                                f"meets {rule} but pieces do not; {attr} not true on the gap",
                                f"confirm the interruption is real; if it is a mislabel, {ef}={ev} continuously so {attr}=true over the merged run (§4.2)"))
                            covered.update((ef, f) for f in gaps)
                    i = j + 1
            # ---- X_STATE_FLICKER
            for field in FLICKER_FIELDS:
                i = 0
                n = len(dense)
                while i < n:
                    if not _definite(dense[i], field):
                        i += 1
                        continue
                    j = i
                    while j + 1 < n and _definite(dense[j + 1], field) and dense[j + 1][field] == dense[i][field]:
                        j += 1
                    # run [i..j] has value dense[i][field]; check sandwich
                    if 0 < i and j < n - 1 and (j - i + 1) <= self.max_flicker:
                        L, R = dense[i - 1], dense[j + 1]
                        if _definite(L, field) and _definite(R, field) and L[field] == R[field] != dense[i][field] \
                                and not any((field, f) in covered for f in range(i, j + 1)):
                            issues.append(self._mk(
                                RULE_FLICKER, qc, clip, dense, i, j, field,
                                f"{field}={dense[i][field]} for {j - i + 1} frame(s) between {field}={L[field]} before and after",
                                f"isolated {j - i + 1}-frame value; check for a stray keyframe, else keep and mark review_reason (§4.1)"))
                    i = j + 1
        return issues


EXTENSION = TemporalExtension()
