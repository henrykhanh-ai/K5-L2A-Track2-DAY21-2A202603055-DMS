# Bonus B — Temporal checker (`submission/bonus/`)

Status: **T10-A done (module + tests + synthetic evaluation + sensitivity analysis + research notes). T10-B (evaluation on the group's `work/after`) is WAITING for T09**
(Quân's normalized AFTER folder). Nothing below is a result on group data. Smoke test on the c3 BEFORE folder: 0 flags (see section 8).

## 1. Requirement and sources read
* STUDENT_LAB.md §8 (hướng B): "nhãn nhảy 1–2 frame, event bị ngắt/kéo dài, drift — tìm biên sai, 15/16 frame, unknown; đo số báo nhầm";
  §7 rubric bonus (+10 tool: PoC, rule/use case with evidence, no auto-fix; +10 experiment: valid+invalid tests, control,
  precision/recall, FP/FN analysis). Interface: `dms_lab/student_extensions/protocol.py`, runner `run.py`.
* Guideline §4.1 (keyframe inheritance, `eye` aggregation), §4.2 (thresholds: eyes_closed ≥16 frames, yawn/phone ≥30; no bridging
  across unknown/outside; end+1), `config/taxonomy.v1.1.yaml`, `config/lab.yaml` (`event_matching.boundary_tolerance_frames: 3`).
* Baseline rules in `dms_lab/base_checks.py` (`check_states`, `check_events`) and tests `tests/test_temporal.py` (T09–T15).
* Technical reference still to be read and cited by the group for the final write-up (the rubric asks for "ít nhất một tài liệu
  kỹ thuật đã đọc"): STUDENT_LAB.md §9 lists Soukupová & Čech 2016 / PERCLOS review. **Not yet read by me — do not claim it.**

## 2. Baseline audit (what already exists)
| Baseline rule | Function | Gap for temporal use |
|---|---|---|
| `EVENT_DURATION` | event row shorter than threshold | needs an event row; silent when the annotator set event=false |
| `EVENT_STATE_CONFLICT` | event true w/o evidence; qualifying evidence run with event false | evidence runs are evaluated **one by one**; two short runs split by 1–3 frames are each "too short" → silent |
| `EVENT_UNKNOWN`, `UNKNOWN_NO_REASON` | unknown handling | no look at value jumps |
| `EVENT_OVERLAP`, `EVENT_RANGE` | structure | – |
| (none) | state value jumps of 1–2 frames | **no rule looks at isolated state runs at all** |

## 3. Options compared (1–5, 5 = best; risk: 5 = lowest FP risk)
| Option | Rubric fit | New QC value | Evidence in docs | Ease | FP risk | Measurable P/R | Verdict |
|---|:-:|:-:|:-:|:-:|:-:|:-:|---|
| D1 State flicker (A·B(1–2)·A) | 5 | 4 | 4 (§4.1 keyframes, §8 "nhảy 1–2 frame") | 5 | 3 | 5 | **chosen** |
| D2 Event gap-split (15+gap+14 ≥ 16) | 5 | 5 | 5 (§4.2 threshold, "ngắt", "15/16") | 4 | 3 | 5 | **chosen** |
| D3 Near-threshold sensitivity (run = thr−2..thr+1) | 3 | 2 | 3 | 5 | 1 (flags correct labels) | 3 | rejected: flags valid labels, no error evidence |
| D4 Stale / drift (label never changes, no keyframes for N frames) | 3 | 3 | 2 (no guideline number for "too long") | 3 | 2 | 2 (no independent truth) | rejected: threshold would be invented |
| D5 Unknown boundary / interpolation errors | 2 | 2 | 3 | 2 | 3 | 2 | rejected: largely covered by `EVENT_UNKNOWN`, `UNKNOWN_NO_REASON` |

## 4. Rules (`temporal_checker.py`, severity always `review`, never an auto-fix)
* **`X_STATE_FLICKER`** — field ∈ {eye, mouth, head, gaze}; a maximal run of ≤ `MAX_FLICKER`=2 frames with one definite value,
  whose left and right neighbours (visible, definite) both carry the **same other** value. Not flagged: runs ≥3 frames (a 4-frame
  blink is the guideline's own example), unknown/occluded runs or neighbours, clip start/end, outside neighbours, `task_frame` holes.
* **`X_EVENT_GAP_SPLIT`** — for each event definition: evidence runs separated by 1..tol (`boundary_tolerance_frames`=3) frames that
  are observed and definite; cluster merged length meets the §4.2 threshold exactly (`timeutil.meets_threshold`) **and** at least
  one piece is not effective on its own (not meeting the threshold and not touching the clip boundary). Not flagged when the
  event attribute is already `true` over the gap (the baseline reports that as `EVENT_STATE_CONFLICT`), nor across unknown/outside.
* A flicker inside a gap already explained by a split flag is suppressed (one root cause, one flag).
* Traceability: `clip_id`, source-frame interval, field, observed/expected text, `evidence_ref` = `states.csv task_frame a..b`
  plus the explicit keyframes next to the interval, `job_id`/`review_url` when the normalized folder carries task IDs.
* Read-only (tested by hashing the input folder), deterministic, no GPU, no machine paths.

## 5. Reproduce
```powershell
$env:PYTHONUTF8=1        # needed once on Windows: one official test reads a file with the default cp1252 codec
python -m pytest -q tests submission/bonus/tests
python submission/bonus/evaluation/eval_temporal.py --out submission/bonus/results/synthetic
python submission/bonus/evaluation/eval_temporal.py --out submission/bonus/results/stress_gap1 --stress 200 --dbl-gap-min 1
python submission/bonus/evaluation/eval_temporal.py --out submission/bonus/results/stress_gap4 --stress 200 --dbl-gap-min 4
# group data (T10-B, only after Quân delivers work/after):
python -m dms_lab.student_extensions.run --module submission.bonus.temporal_checker --input work/after --out reports/x
```

## 6. Results — SYNTHETIC ONLY
Evidence files: `results/*/metrics.json|md`. Unit of evaluation: one flag = one expected interval; match = same rule and field
and overlapping frames; one-to-one.

| Set | TP | FP | FN | Precision | Recall | Note |
|---|--:|--:|--:|--:|--:|---|
| 21 hand cases (`synthetic`) | 10 | 0 | 0 | 1.00 | 1.00 | cases written together with the rules → **consistency check, not an accuracy estimate** |
| 200 seeded clips, re-opening gap ≥4 frames (`stress_gap4`) | 93 | 0 | 0 | 1.00 | 1.00 | generator never produces the ambiguous case → also circular |
| 200 seeded clips, re-opening gap 1–3 frames labelled *legit* (`stress_gap1`) | 90 | 178 | 0 | 0.34 | 1.00 | adversarial: see FP analysis |

Baseline checker flags 3/10 of the hand-case intervals and 3/90 in `stress_gap1` (control: it is silent on the 15/16-frame split
and on isolated jumps — the added value).

## 7. FP/FN analysis and limits
* **All 178 FPs in `stress_gap1` have one cause:** two blinks separated by a 1–3-frame re-opening (33–100 ms) that the generator
  declares legitimate (112 `GAP_SPLIT`, 66 `STATE_FLICKER`). Whether such a label is an error is a **judgement the data must settle**:
  if real annotators label re-openings < 4 frames as errors, precision on real data is high; if they are genuine, expect many FPs.
  Mitigation: severity `review`, `gap_tol` / `max_flicker` are constructor parameters (set `gap_tol=0` to disable the split rule).
* FN: none observed on synthetic data, but only for patterns the generator knows. Unflagged by design: flickers of ≥3 frames,
  gaps > tol, defects in `eye_left`/`eye_right` alone (only the aggregate `eye` is checked), drift/stale labels, landmark data.
* A 1–2 frame `half` between `closed` frames can be a real partial re-opening; the rule cannot see the image.
* Tolerance 3 is borrowed from `lab.yaml` (B3 for event matching), not derived from a physiological source.
* Group data: no real numbers yet. If `work/after` has too few true positives to estimate recall, report **N/A** (do not substitute
  flag counts for accuracy). Ground truth for T10-B must come from the reviewers' `review_log.csv` decisions
  (`confirmed`/`fixed` vs `false_positive`), not from the checkers' own output.

## 8. Sensitivity analysis and smoke test (added)
* Script: `evaluation/eval_sensitivity.py`; outputs `results/sensitivity/sensitivity.{md,json}` (200 seeded clips, seed 21, two generator settings).
  Grid: `gap_tol` ∈ {0,1,2,3} × `max_flicker` ∈ {1,2}; every cell scored under three assumptions about the 196 ambiguous 1–3-frame re-openings
  (A = legit → FP, B = error → TP, C = excluded). All cells are reported; nothing was tuned.
* Default config (`gap_tol=3`, `max_flicker=2`): with the ambiguous cases flagged 129 flags/100 clips, versus 41.5/100 when none exist; precision 0.31 under A, 1.00 under B/C.
  So the rule's value depends on what annotators do with 1–3 frame re-openings — to be settled on real reviewed data (T10-B), not by this synthetic study.
* Lowering `max_flicker` to 1 halves the workload but cuts recall on injected defects to about 0.57 at best (set `dbl_gap_min=4`, `gap_tol=3`); disabling the split rule (`gap_tol=0`) makes the flicker rule fire on the same frames, so the rule type no longer matches the injected truth.
* Overlapping flag pairs are 0 in every cell (a flicker inside a split gap is suppressed).
* Smoke test on c3 BEFORE (`work/before`): `python -m dms_lab.student_extensions.run --module submission.bonus.temporal_checker --input work/before --out reports/before_x` → 0 flags. This is a compatibility check, not an evaluation; it says nothing about precision or recall.
* Literature notes: `RESEARCH.md` (sources verified to exist; not read in full).
