# Synthetic evaluation (NOT group data)

Cases: 21

| Scope | TP | FP | FN | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|
| overall | 10 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| X_EVENT_GAP_SPLIT | 5 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| X_STATE_FLICKER | 5 | 0 | 0 | 1.000 | 1.000 | 1.000 |

Baseline checker flags on the expected intervals: 3/10

| Case | Expected | Predicted | FP | FN |
|---|---|---|---|---|
| P1_split_2frame_half | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 30, 60)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 30, 60)] | [] | [] |
| P2_split_1frame_open | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 30, 70)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 30, 70)] | [] | [] |
| P3_split_gap_equals_tol | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 30, 62)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 30, 62)] | [] | [] |
| P4_flicker_mouth | [('X_STATE_FLICKER', 'mouth', 40, 41)] | [('X_STATE_FLICKER', 'mouth', 40, 41)] | [] | [] |
| P5_flicker_gaze_1frame | [('X_STATE_FLICKER', 'gaze', 50, 50)] | [('X_STATE_FLICKER', 'gaze', 50, 50)] | [] | [] |
| P6_flicker_head | [('X_STATE_FLICKER', 'head', 70, 71)] | [('X_STATE_FLICKER', 'head', 70, 71)] | [] | [] |
| P7_yawn_split_1frame | [('X_EVENT_GAP_SPLIT', 'yawn_event', 20, 75)] | [('X_EVENT_GAP_SPLIT', 'yawn_event', 20, 75)] | [] | [] |
| P8_phone_split_2frame | [('X_EVENT_GAP_SPLIT', 'phone_event', 10, 50)] | [('X_EVENT_GAP_SPLIT', 'phone_event', 10, 50)] | [] | [] |
| N1_blink_4frame | [] | [] | [] | [] |
| N2_valid_event_16 | [] | [] | [] | [] |
| N3_gap_longer_than_tol | [] | [] | [] | [] |
| N4_gap_is_unknown | [] | [] | [] | [] |
| N5_gap_is_outside | [] | [] | [] | [] |
| P9_bridged_event_state_flicker | [('X_STATE_FLICKER', 'eye', 45, 46)] | [('X_STATE_FLICKER', 'eye', 45, 46)] | [] | [] |
| P10_both_pieces_valid_flicker_only | [('X_STATE_FLICKER', 'eye', 51, 52)] | [('X_STATE_FLICKER', 'eye', 51, 52)] | [] | [] |
| N8_clip_start_not_sandwiched | [] | [] | [] | [] |
| N9_clip_end_not_sandwiched | [] | [] | [] | [] |
| N10_flicker_into_unknown | [] | [] | [] | [] |
| N11_run_of_4 | [] | [] | [] | [] |
| N12_followed_by_outside | [] | [] | [] | [] |
| N13_changes_into_other_value | [] | [] | [] | [] |
