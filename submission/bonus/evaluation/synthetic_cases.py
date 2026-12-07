"""Label-level synthetic clips with INDEPENDENT expected outcomes (no media, no faces).

Each case = per-frame state list + a hand-declared list of expected flags ``(rule, field, first, last)`` in task
frames. Expectations are derived from the guideline arithmetic written next to each case, never from the checker.
Synthetic only: results on these cases are NOT results on the group's data.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tests"))
from helpers import apply, states  # noqa: E402

CLOSED = dict(eye_left="closed", eye_right="closed", eye="closed")
HALF = dict(eye_left="half", eye_right="half", eye="half")
UNK_EYE = dict(eye_left="unknown", eye_right="unknown", eye="unknown", review_reason="blur", can_review="true")
EV = "eyes_closed_event"
F, G = "X_STATE_FLICKER", "X_EVENT_GAP_SPLIT"


def _closed(s, a, b, event):
    return apply(s, a, b, **CLOSED, **{EV: "true" if event else "false"})


def cases() -> dict[str, dict]:
    out: dict[str, dict] = {}

    def add(name, seq, expected, note):
        out[name] = {"states": seq, "expected": sorted(expected), "note": note}

    # ---- positives (a flag is expected)
    s = _closed(states(120), 30, 44, False); s = apply(s, 45, 46, **HALF, **{EV: "false"}); s = _closed(s, 47, 60, False)
    add("P1_split_2frame_half", s, [(G, EV, 30, 60)], "15+2 half+14: pieces 15,14 <16 but merged 31>=16 (baseline silent)")
    s = _closed(states(120), 30, 44, False); s = apply(s, 45, 45, eye_left="open", eye_right="open", eye="open", **{EV: "false"}); s = _closed(s, 46, 70, False)
    add("P2_split_1frame_open", s, [(G, EV, 30, 70)], "15 + 1 open + 25: first piece 15 fails, merged 41")
    s = _closed(states(120), 30, 44, False); s = apply(s, 45, 47, **HALF, **{EV: "false"}); s = _closed(s, 48, 62, False)
    add("P3_split_gap_equals_tol", s, [(G, EV, 30, 62)], "15 + 3 + 15 = 33 merged, gap == tolerance 3")
    s = apply(states(120), 40, 41, mouth="talk"); 
    add("P4_flicker_mouth", s, [(F, "mouth", 40, 41)], "closed x2 talk closed: 2-frame jump")
    s = apply(states(120), 50, 50, gaze="mirror")
    add("P5_flicker_gaze_1frame", s, [(F, "gaze", 50, 50)], "road mirror road: 1 frame")
    s = apply(states(120), 70, 71, head="left")
    add("P6_flicker_head", s, [(F, "head", 70, 71)], "front left front")
    s = apply(states(150), 20, 48, mouth="yawn", yawn_event="false"); s = apply(s, 49, 49, mouth="talk"); s = apply(s, 50, 75, mouth="yawn", yawn_event="false")
    add("P7_yawn_split_1frame", s, [(G, "yawn_event", 20, 75)],
        "29+1+26 yawn: pieces 29 and 26 < 30, merged 56 >= 30; flicker suppressed (already explained by split)")
    s = apply(states(150), 10, 40, gaze="phone", phone_event="false"); s = apply(s, 41, 42, gaze="road"); s = apply(s, 43, 50, gaze="phone", phone_event="false")
    add("P8_phone_split_2frame", s, [(G, "phone_event", 10, 50)], "31 piece is effective, 8 piece is not; merged 41")

    # ---- negatives (NO flag expected): the false-positive traps
    s = _closed(states(120), 30, 33, False)
    add("N1_blink_4frame", s, [], "4-frame blink, both sides open: >=3 frames is not a flicker (§4.2 example)")
    s = _closed(states(120), 30, 45, True)
    add("N2_valid_event_16", s, [], "16 closed frames, event true: valid")
    s = _closed(states(120), 30, 44, False); s = apply(s, 45, 49, **HALF, **{EV: "false"}); s = _closed(s, 50, 64, False)
    add("N3_gap_longer_than_tol", s, [], "gap 5 > tol 3: real interruption, not flagged")
    s = _closed(states(120), 30, 44, False); s = apply(s, 45, 46, **UNK_EYE, **{EV: "unknown"}); s = _closed(s, 47, 60, False)
    add("N4_gap_is_unknown", s, [], "gap frames unknown/blur: guideline forbids bridging across unknown")
    s = _closed(states(120), 30, 44, False); s = apply(s, 45, 46, outside=True); s = _closed(s, 47, 60, False)
    add("N5_gap_is_outside", s, [], "gap frames outside: never bridged")
    s = _closed(states(120), 30, 44, True); s = apply(s, 45, 46, **HALF, **{EV: "true"}); s = _closed(s, 47, 60, True)
    add("P9_bridged_event_state_flicker", s, [(F, "eye", 45, 46)], "event=true across a 2-frame half gap: no GAP_SPLIT (baseline EVENT_STATE_CONFLICT owns the event side), the state flicker itself is still reported")
    s = _closed(states(120), 30, 50, True); s = apply(s, 51, 52, **HALF, **{EV: "false"}); s = _closed(s, 53, 75, True)
    add("P10_both_pieces_valid_flicker_only", s, [(F, "eye", 51, 52)], "21+2+23: each piece meets >0.5 s so no GAP_SPLIT; the 2-frame half is still a state flicker")
    s = apply(states(120), 0, 1, mouth="talk")
    add("N8_clip_start_not_sandwiched", s, [], "value change at clip start has no left neighbour")
    s = apply(states(120), 118, 119, mouth="talk")
    add("N9_clip_end_not_sandwiched", s, [], "value change at clip end has no right neighbour")
    s = apply(states(120), 40, 41, mouth="unknown", review_reason="occlusion", can_review="true")
    add("N10_flicker_into_unknown", s, [], "unknown with a reason is not a definite jump")
    s = apply(states(120), 40, 43, mouth="talk")
    add("N11_run_of_4", s, [], "4 frames >= MAX_FLICKER+1: plausible real action")
    s = apply(states(120), 40, 41, mouth="talk"); s = apply(s, 42, 42, outside=True)
    add("N12_followed_by_outside", s, [], "right neighbour is outside -> not sandwiched")
    s = apply(states(120), 40, 40, mouth="talk"); s = apply(s, 41, 41, mouth="yawn")
    add("N13_changes_into_other_value", s, [], "closed talk yawn closed: neighbours differ across the run; run is 'talk' 1 frame then 'yawn' 1 frame; "
        "sandwich needs the SAME value both sides of one run")
    return out


# --------------------------------------------------------------------------------------------------------------
# Seeded stress set: natural variation (legit blinks, double blinks, talk/turn segments) + injected defects whose
# truth is recorded AT INJECTION TIME (not read back from the checker). Double blinks with a 1–3 frame open gap
# are deliberately included: they are legitimate labels that the gap rule can mistake for a split event.
# --------------------------------------------------------------------------------------------------------------
def random_clip(rng, n=150, dbl_gap_min=1, amb=None):
    s = states(n)
    expected = []
    pools = {"mouth": ["closed", "talk"], "head": ["front", "left", "right"], "gaze": ["road", "mirror", "cluster"]}
    for field, pool in pools.items():
        t, cur = 0, pool[0]
        while t < n:
            L = rng.randint(4, 40)
            nxt = rng.choice([v for v in pool if v != cur])
            apply(s, t, min(n - 1, t + L - 1), **{field: cur})
            t, cur = t + L, nxt
    free = list(range(10, n - 25))
    t = 10
    while t < n - 30:                                  # legit eye activity
        kind = rng.choice(["blink", "blink", "double", "long", "none"])
        if kind == "blink":
            L = rng.randint(4, 12); _closed(s, t, t + L - 1, False); t += L + rng.randint(8, 25)
        elif kind == "double":
            a, g, b = rng.randint(4, 10), rng.randint(dbl_gap_min, max(dbl_gap_min, 3) if dbl_gap_min <= 3 else dbl_gap_min + 6), rng.randint(4, 10)
            if amb is not None and g <= 3:
                amb.append((t, t + a + g + b - 1, t + a, t + a + g - 1))   # (span start, span end, gap start, gap end)
            _closed(s, t, t + a - 1, False); apply(s, t + a, t + a + g - 1, eye_left="open", eye_right="open", eye="open", **{EV: "false"})
            _closed(s, t + a + g, t + a + g + b - 1, False); t += a + g + b + rng.randint(8, 25)
        elif kind == "long":
            L = rng.randint(16, 30); _closed(s, t, t + L - 1, True); t += L + rng.randint(8, 25)
        else:
            t += rng.randint(8, 25)
    return s, expected


def inject(rng, s, expected):
    """Inject at most one defect into a stretch that is fully 'open'/stable, recording truth."""
    n = len(s)
    mode = rng.choice(["flicker", "split", "none"])
    if mode == "none":
        return s, expected, "none"
    if mode == "flicker":
        # field-level flicker only inside a stable >=10-frame stretch of 'mouth'
        for _ in range(50):
            a = rng.randint(5, n - 15)
            if all(s[i]["mouth"] == s[a]["mouth"] for i in range(a - 3, a + 8)) and all(s[i]["eye"] == "open" for i in range(a - 1, a + 4)):
                L = rng.randint(1, 2); other = "yawn" if s[a]["mouth"] != "yawn" else "talk"
                apply(s, a, a + L - 1, mouth=other)
                if other == "yawn":
                    apply(s, a, a + L - 1, yawn_event="false")
                expected.append((F, "mouth", a, a + L - 1))
                return s, expected, "flicker"
        return s, expected, "none"
    for _ in range(50):                                # split: needs 40 clean open frames
        a = rng.randint(20, n - 60)
        if all(s[i]["eye"] == "open" for i in range(a - 2, a + 40)):
            p1, g, p2 = rng.randint(8, 15), rng.randint(1, 3), rng.randint(8, 15)
            if p1 + g + p2 < 16 or p1 >= 16 or p2 >= 16:
                continue
            _closed(s, a, a + p1 - 1, False)
            apply(s, a + p1, a + p1 + g - 1, eye_left="half", eye_right="half", eye="half", **{EV: "false"})
            _closed(s, a + p1 + g, a + p1 + g + p2 - 1, False)
            expected.append((G, EV, a, a + p1 + g + p2 - 1))
            return s, expected, "split"
    return s, expected, "none"
