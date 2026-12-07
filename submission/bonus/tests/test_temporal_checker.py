"""Tests for Bonus B. Expected outcomes come from hand-written guideline arithmetic in evaluation/synthetic_cases.py
(not from the checker). Run: python -m pytest -q submission/bonus/tests"""
import csv
import hashlib
import sys
from pathlib import Path

import pytest

BONUS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BONUS / "evaluation"))

from helpers import CFG, write_manifest, write_video  # noqa: E402
from synthetic_cases import cases  # noqa: E402
from eval_temporal import match, run_case  # noqa: E402

from dms_lab.normalize import run_normalize  # noqa: E402
from dms_lab.student_extensions import Extension, ExtensionContext  # noqa: E402
from dms_lab.student_extensions import run as ext_run  # noqa: E402
from submission.bonus.temporal_checker import EXTENSION, TemporalExtension  # noqa: E402

CASES = cases()


def test_protocol_and_rule_ids():
    assert isinstance(EXTENSION, Extension)
    assert all(r.startswith("X_") for r in EXTENSION.rule_ids)


@pytest.mark.parametrize("name", sorted(CASES))
def test_case_matches_hand_written_truth(tmp_path, name):
    c = CASES[name]
    pred, _base, rc = run_case(tmp_path, name, c["states"])
    tp, fp, fn = match(pred, [tuple(e) for e in c["expected"]])
    assert rc == 0
    assert not fp and not fn, f"{name}: FP={fp} FN={fn} ({c['note']})"


def test_valid_fixture_has_no_flags():
    """Official clean public fixture must produce zero X_ flags."""
    from dms_lab.student_extensions.run import _read
    repo = Path(__file__).resolve().parents[3]
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        res = run_normalize(repo / "fixtures/public/clean", Path(td) / "w", CFG, manifest_dir=repo / "fixtures/public/manifest")
        w = Path(td) / "w"
        ctx = ExtensionContext(w, CFG, _read(w / "states.csv"), _read(w / "landmarks.csv"), _read(w / "faces.csv"), _read(w / "events.csv"))
        assert EXTENSION.run(ctx) == []


def test_corrupt_fixture_seeded_defects_are_not_temporal_flicker():
    """The public C1 defect (15-frame event) is a baseline rule; the extension must not duplicate it."""
    from dms_lab.student_extensions.run import _read
    repo = Path(__file__).resolve().parents[3]
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        run_normalize(repo / "fixtures/public/corrupt", Path(td) / "w", CFG, manifest_dir=repo / "fixtures/public/manifest")
        w = Path(td) / "w"
        ctx = ExtensionContext(w, CFG, _read(w / "states.csv"), [], [], _read(w / "events.csv"))
        assert [i for i in EXTENSION.run(ctx) if i.rule_id == "X_EVENT_GAP_SPLIT"] == []


def _hash_dir(d: Path):
    return {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(d.iterdir()) if p.is_file()}


def test_input_folder_is_not_modified(tmp_path):
    c = CASES["P1_split_2frame_half"]
    run_case(tmp_path, "x", c["states"])
    before = _hash_dir(tmp_path / "work")
    rc = ext_run.main(["--module", "submission.bonus.temporal_checker", "--input", str(tmp_path / "work"), "--out", str(tmp_path / "o2")])
    assert rc == 0 and _hash_dir(tmp_path / "work") == before


def test_deterministic_and_traceable(tmp_path):
    c = CASES["P1_split_2frame_half"]
    run_case(tmp_path, "x", c["states"])
    rows = lambda: list(csv.DictReader((tmp_path / "xout" / "issues.csv").open(encoding="utf-8")))
    a = rows()
    ext_run.main(["--module", "submission.bonus.temporal_checker", "--input", str(tmp_path / "work"), "--out", str(tmp_path / "xout")])
    assert rows() == a
    r = a[0]
    assert r["clip_id"] == "c1" and (r["source_frame_start"], r["source_frame_end"]) == ("30", "60")
    assert "task_frame 30..60" in r["evidence_ref"] and r["severity"] == "review" and r["observed"] and r["expected"]


def test_empty_and_missing_data_do_not_crash(tmp_path):
    ctx = ExtensionContext(tmp_path, CFG, [], [], [], [])
    assert EXTENSION.run(ctx) == []


def test_missing_task_frame_is_not_bridged(tmp_path):
    """A hole in task_frame numbering (fail closed) must break both rules."""
    c = CASES["P4_flicker_mouth"]
    run_case(tmp_path, "x", c["states"])
    from dms_lab.student_extensions.run import _read
    w = tmp_path / "work"
    rows = [r for r in _read(w / "states.csv") if r["task_frame"] != "42"]       # delete the frame after the flicker
    ctx = ExtensionContext(w, CFG, rows, [], [], _read(w / "events.csv"))
    assert EXTENSION.run(ctx) == []


def test_parameters_are_respected(tmp_path):
    c = CASES["P3_split_gap_equals_tol"]
    run_case(tmp_path, "x", c["states"])
    from dms_lab.student_extensions.run import _read
    w = tmp_path / "work"
    ctx = ExtensionContext(w, CFG, _read(w / "states.csv"), [], [], _read(w / "events.csv"))
    assert len(TemporalExtension(gap_tol=3).run(ctx)) == 1
    assert [i for i in TemporalExtension(gap_tol=2).run(ctx) if i.rule_id == "X_EVENT_GAP_SPLIT"] == []
