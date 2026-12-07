# Synthetic evaluation (NOT group data)

Cases: 221

| Scope | TP | FP | FN | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|
| overall | 90 | 178 | 0 | 0.336 | 1.000 | 0.503 |
| X_EVENT_GAP_SPLIT | 14 | 112 | 0 | 0.111 | 1.000 | 0.200 |
| X_STATE_FLICKER | 76 | 66 | 0 | 0.535 | 1.000 | 0.697 |

Baseline checker flags on the expected intervals: 3/90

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
| S000_flicker | [('X_STATE_FLICKER', 'mouth', 130, 130)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 52, 67), ('X_STATE_FLICKER', 'eye', 95, 96), ('X_STATE_FLICKER', 'mouth', 130, 130)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 52, 67), ('X_STATE_FLICKER', 'eye', 95, 96)] | [] |
| S001_flicker | [('X_STATE_FLICKER', 'mouth', 99, 100)] | [('X_STATE_FLICKER', 'mouth', 99, 100)] | [] | [] |
| S002_none | [] | [] | [] | [] |
| S003_none | [] | [] | [] | [] |
| S004_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 74, 90)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 74, 90)] | [] |
| S005_none | [] | [] | [] | [] |
| S006_none | [] | [('X_STATE_FLICKER', 'eye', 33, 34)] | [('X_STATE_FLICKER', 'eye', 33, 34)] | [] |
| S007_none | [] | [] | [] | [] |
| S008_flicker | [('X_STATE_FLICKER', 'mouth', 55, 55)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 105, 123), ('X_STATE_FLICKER', 'eye', 20, 20), ('X_STATE_FLICKER', 'mouth', 55, 55)] | [('X_STATE_FLICKER', 'eye', 20, 20), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 105, 123)] | [] |
| S009_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 70, 89), ('X_STATE_FLICKER', 'eye', 43, 43)] | [('X_STATE_FLICKER', 'eye', 43, 43), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 70, 89)] | [] |
| S010_none | [] | [('X_STATE_FLICKER', 'eye', 47, 47)] | [('X_STATE_FLICKER', 'eye', 47, 47)] | [] |
| S011_flicker | [('X_STATE_FLICKER', 'mouth', 11, 11)] | [('X_STATE_FLICKER', 'mouth', 11, 11)] | [] | [] |
| S012_flicker | [('X_STATE_FLICKER', 'mouth', 98, 99)] | [('X_STATE_FLICKER', 'mouth', 98, 99)] | [] | [] |
| S013_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 96, 111)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 96, 111)] | [] |
| S014_none | [] | [] | [] | [] |
| S015_flicker | [('X_STATE_FLICKER', 'mouth', 116, 116)] | [('X_STATE_FLICKER', 'mouth', 116, 116)] | [] | [] |
| S016_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 38, 57)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 38, 57)] | [] |
| S017_split | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 88, 110)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 67, 82), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 88, 110)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 67, 82)] | [] |
| S018_flicker | [('X_STATE_FLICKER', 'mouth', 23, 23)] | [('X_STATE_FLICKER', 'eye', 51, 51), ('X_STATE_FLICKER', 'mouth', 23, 23)] | [('X_STATE_FLICKER', 'eye', 51, 51)] | [] |
| S019_flicker | [('X_STATE_FLICKER', 'mouth', 100, 101)] | [('X_STATE_FLICKER', 'mouth', 100, 101)] | [] | [] |
| S020_none | [] | [] | [] | [] |
| S021_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 75, 94)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 75, 94)] | [] |
| S022_none | [] | [] | [] | [] |
| S023_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 37, 52), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 105, 121)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 37, 52), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 105, 121)] | [] |
| S024_flicker | [('X_STATE_FLICKER', 'mouth', 53, 54)] | [('X_STATE_FLICKER', 'mouth', 53, 54)] | [] | [] |
| S025_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 29, 45), ('X_STATE_FLICKER', 'eye', 117, 118)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 29, 45), ('X_STATE_FLICKER', 'eye', 117, 118)] | [] |
| S026_flicker | [('X_STATE_FLICKER', 'mouth', 57, 57)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 76, 94), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 108, 123), ('X_STATE_FLICKER', 'mouth', 57, 57)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 76, 94), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 108, 123)] | [] |
| S027_none | [] | [] | [] | [] |
| S028_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 27)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 27)] | [] |
| S029_split | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 55, 82)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 44, 82)] | [] | [] |
| S030_none | [] | [] | [] | [] |
| S031_none | [] | [('X_STATE_FLICKER', 'eye', 63, 63)] | [('X_STATE_FLICKER', 'eye', 63, 63)] | [] |
| S032_none | [] | [] | [] | [] |
| S033_flicker | [('X_STATE_FLICKER', 'mouth', 118, 118)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 84, 101), ('X_STATE_FLICKER', 'mouth', 118, 118)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 84, 101)] | [] |
| S034_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 63, 79), ('X_STATE_FLICKER', 'eye', 117, 117)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 63, 79), ('X_STATE_FLICKER', 'eye', 117, 117)] | [] |
| S035_none | [] | [] | [] | [] |
| S036_none | [] | [('X_STATE_FLICKER', 'eye', 15, 15)] | [('X_STATE_FLICKER', 'eye', 15, 15)] | [] |
| S037_flicker | [('X_STATE_FLICKER', 'mouth', 80, 80)] | [('X_STATE_FLICKER', 'mouth', 80, 80)] | [] | [] |
| S038_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 41, 57)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 41, 57)] | [] |
| S039_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 79, 95), ('X_STATE_FLICKER', 'eye', 17, 17), ('X_STATE_FLICKER', 'eye', 47, 48), ('X_STATE_FLICKER', 'eye', 118, 119)] | [('X_STATE_FLICKER', 'eye', 17, 17), ('X_STATE_FLICKER', 'eye', 47, 48), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 79, 95), ('X_STATE_FLICKER', 'eye', 118, 119)] | [] |
| S040_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 26, 41), ('X_STATE_FLICKER', 'eye', 113, 113)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 26, 41), ('X_STATE_FLICKER', 'eye', 113, 113)] | [] |
| S041_flicker | [('X_STATE_FLICKER', 'mouth', 67, 68)] | [('X_STATE_FLICKER', 'mouth', 67, 68)] | [] | [] |
| S042_flicker | [('X_STATE_FLICKER', 'mouth', 75, 75)] | [('X_STATE_FLICKER', 'eye', 66, 66), ('X_STATE_FLICKER', 'mouth', 75, 75)] | [('X_STATE_FLICKER', 'eye', 66, 66)] | [] |
| S043_none | [] | [('X_STATE_FLICKER', 'eye', 64, 65)] | [('X_STATE_FLICKER', 'eye', 64, 65)] | [] |
| S044_flicker | [('X_STATE_FLICKER', 'mouth', 124, 125)] | [('X_STATE_FLICKER', 'mouth', 124, 125)] | [] | [] |
| S045_split | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 69, 96)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 26), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 36, 96)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 26)] | [] |
| S046_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 26), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 79, 96)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 26), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 79, 96)] | [] |
| S047_none | [] | [] | [] | [] |
| S048_none | [] | [('X_STATE_FLICKER', 'eye', 74, 75)] | [('X_STATE_FLICKER', 'eye', 74, 75)] | [] |
| S049_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 106, 121), ('X_STATE_FLICKER', 'eye', 14, 15)] | [('X_STATE_FLICKER', 'eye', 14, 15), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 106, 121)] | [] |
| S050_none | [] | [] | [] | [] |
| S051_none | [] | [] | [] | [] |
| S052_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 31, 49)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 31, 49)] | [] |
| S053_flicker | [('X_STATE_FLICKER', 'mouth', 11, 12)] | [('X_STATE_FLICKER', 'eye', 79, 79), ('X_STATE_FLICKER', 'mouth', 11, 12)] | [('X_STATE_FLICKER', 'eye', 79, 79)] | [] |
| S054_none | [] | [] | [] | [] |
| S055_flicker | [('X_STATE_FLICKER', 'mouth', 113, 113)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 25), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 61, 78), ('X_STATE_FLICKER', 'mouth', 113, 113)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 25), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 61, 78)] | [] |
| S056_flicker | [('X_STATE_FLICKER', 'mouth', 121, 121)] | [('X_STATE_FLICKER', 'eye', 67, 68), ('X_STATE_FLICKER', 'mouth', 121, 121)] | [('X_STATE_FLICKER', 'eye', 67, 68)] | [] |
| S057_none | [] | [] | [] | [] |
| S058_none | [] | [('X_STATE_FLICKER', 'eye', 27, 27)] | [('X_STATE_FLICKER', 'eye', 27, 27)] | [] |
| S059_flicker | [('X_STATE_FLICKER', 'mouth', 99, 99)] | [('X_STATE_FLICKER', 'eye', 25, 26), ('X_STATE_FLICKER', 'eye', 119, 120), ('X_STATE_FLICKER', 'mouth', 99, 99)] | [('X_STATE_FLICKER', 'eye', 25, 26), ('X_STATE_FLICKER', 'eye', 119, 120)] | [] |
| S060_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 105, 125), ('X_STATE_FLICKER', 'eye', 35, 35), ('X_STATE_FLICKER', 'eye', 84, 84)] | [('X_STATE_FLICKER', 'eye', 35, 35), ('X_STATE_FLICKER', 'eye', 84, 84), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 105, 125)] | [] |
| S061_none | [] | [('X_STATE_FLICKER', 'eye', 41, 42)] | [('X_STATE_FLICKER', 'eye', 41, 42)] | [] |
| S062_flicker | [('X_STATE_FLICKER', 'mouth', 95, 96)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 60, 76), ('X_STATE_FLICKER', 'mouth', 95, 96)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 60, 76)] | [] |
| S063_none | [] | [] | [] | [] |
| S064_flicker | [('X_STATE_FLICKER', 'mouth', 107, 108)] | [('X_STATE_FLICKER', 'mouth', 107, 108)] | [] | [] |
| S065_flicker | [('X_STATE_FLICKER', 'mouth', 127, 127)] | [('X_STATE_FLICKER', 'mouth', 127, 127)] | [] | [] |
| S066_none | [] | [] | [] | [] |
| S067_none | [] | [] | [] | [] |
| S068_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 89, 111)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 89, 111)] | [] |
| S069_flicker | [('X_STATE_FLICKER', 'mouth', 17, 17)] | [('X_STATE_FLICKER', 'mouth', 17, 17)] | [] | [] |
| S070_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 63, 80), ('X_STATE_FLICKER', 'eye', 116, 117)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 63, 80), ('X_STATE_FLICKER', 'eye', 116, 117)] | [] |
| S071_none | [] | [] | [] | [] |
| S072_none | [] | [] | [] | [] |
| S073_none | [] | [('X_STATE_FLICKER', 'eye', 16, 16), ('X_STATE_FLICKER', 'eye', 96, 97)] | [('X_STATE_FLICKER', 'eye', 16, 16), ('X_STATE_FLICKER', 'eye', 96, 97)] | [] |
| S074_flicker | [('X_STATE_FLICKER', 'mouth', 120, 121)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 42, 62), ('X_STATE_FLICKER', 'mouth', 120, 121)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 42, 62)] | [] |
| S075_none | [] | [] | [] | [] |
| S076_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 25), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 44, 61)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 25), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 44, 61)] | [] |
| S077_flicker | [('X_STATE_FLICKER', 'mouth', 38, 39)] | [('X_STATE_FLICKER', 'eye', 101, 101), ('X_STATE_FLICKER', 'mouth', 38, 39)] | [('X_STATE_FLICKER', 'eye', 101, 101)] | [] |
| S078_flicker | [('X_STATE_FLICKER', 'mouth', 90, 90)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 113, 129), ('X_STATE_FLICKER', 'mouth', 90, 90)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 113, 129)] | [] |
| S079_none | [] | [] | [] | [] |
| S080_flicker | [('X_STATE_FLICKER', 'mouth', 127, 128)] | [('X_STATE_FLICKER', 'mouth', 127, 128)] | [] | [] |
| S081_none | [] | [] | [] | [] |
| S082_none | [] | [] | [] | [] |
| S083_flicker | [('X_STATE_FLICKER', 'mouth', 114, 115)] | [('X_STATE_FLICKER', 'mouth', 114, 115)] | [] | [] |
| S084_flicker | [('X_STATE_FLICKER', 'mouth', 65, 66)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 71, 87), ('X_STATE_FLICKER', 'mouth', 65, 66)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 71, 87)] | [] |
| S085_flicker | [('X_STATE_FLICKER', 'mouth', 127, 127)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 30), ('X_STATE_FLICKER', 'eye', 53, 54), ('X_STATE_FLICKER', 'mouth', 127, 127)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 30), ('X_STATE_FLICKER', 'eye', 53, 54)] | [] |
| S086_flicker | [('X_STATE_FLICKER', 'mouth', 129, 130)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 48, 69), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 81, 101), ('X_STATE_FLICKER', 'mouth', 129, 130)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 48, 69), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 81, 101)] | [] |
| S087_none | [] | [] | [] | [] |
| S088_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 72, 87)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 72, 87)] | [] |
| S089_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 54, 69)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 54, 69)] | [] |
| S090_flicker | [('X_STATE_FLICKER', 'mouth', 83, 83)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 38, 57), ('X_STATE_FLICKER', 'mouth', 83, 83)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 38, 57)] | [] |
| S091_none | [] | [] | [] | [] |
| S092_none | [] | [] | [] | [] |
| S093_flicker | [('X_STATE_FLICKER', 'mouth', 108, 109)] | [('X_STATE_FLICKER', 'eye', 94, 94), ('X_STATE_FLICKER', 'mouth', 108, 109)] | [('X_STATE_FLICKER', 'eye', 94, 94)] | [] |
| S094_flicker | [('X_STATE_FLICKER', 'mouth', 125, 126)] | [('X_STATE_FLICKER', 'eye', 34, 34), ('X_STATE_FLICKER', 'mouth', 125, 126)] | [('X_STATE_FLICKER', 'eye', 34, 34)] | [] |
| S095_flicker | [('X_STATE_FLICKER', 'mouth', 5, 5)] | [('X_STATE_FLICKER', 'eye', 19, 19), ('X_STATE_FLICKER', 'mouth', 5, 5)] | [('X_STATE_FLICKER', 'eye', 19, 19)] | [] |
| S096_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 27), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 48, 63)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 27), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 48, 63)] | [] |
| S097_flicker | [('X_STATE_FLICKER', 'mouth', 116, 117)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 33, 51), ('X_STATE_FLICKER', 'mouth', 116, 117)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 33, 51)] | [] |
| S098_none | [] | [('X_STATE_FLICKER', 'eye', 37, 37)] | [('X_STATE_FLICKER', 'eye', 37, 37)] | [] |
| S099_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 48, 66), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 76, 94)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 48, 66), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 76, 94)] | [] |
| S100_none | [] | [('X_STATE_FLICKER', 'eye', 90, 91)] | [('X_STATE_FLICKER', 'eye', 90, 91)] | [] |
| S101_none | [] | [('X_STATE_FLICKER', 'eye', 14, 14)] | [('X_STATE_FLICKER', 'eye', 14, 14)] | [] |
| S102_flicker | [('X_STATE_FLICKER', 'mouth', 62, 62)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 75, 92), ('X_STATE_FLICKER', 'mouth', 62, 62)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 75, 92)] | [] |
| S103_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 27), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 37, 57)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 27), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 37, 57)] | [] |
| S104_none | [] | [('X_STATE_FLICKER', 'eye', 33, 34)] | [('X_STATE_FLICKER', 'eye', 33, 34)] | [] |
| S105_none | [] | [] | [] | [] |
| S106_none | [] | [] | [] | [] |
| S107_none | [] | [] | [] | [] |
| S108_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 54, 69), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 105, 121)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 54, 69), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 105, 121)] | [] |
| S109_flicker | [('X_STATE_FLICKER', 'mouth', 73, 74)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 19, 36), ('X_STATE_FLICKER', 'mouth', 73, 74)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 19, 36)] | [] |
| S110_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 91, 107), ('X_STATE_FLICKER', 'eye', 61, 61)] | [('X_STATE_FLICKER', 'eye', 61, 61), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 91, 107)] | [] |
| S111_flicker | [('X_STATE_FLICKER', 'mouth', 60, 60)] | [('X_STATE_FLICKER', 'mouth', 60, 60)] | [] | [] |
| S112_flicker | [('X_STATE_FLICKER', 'mouth', 78, 79)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 25), ('X_STATE_FLICKER', 'mouth', 78, 79)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 25)] | [] |
| S113_flicker | [('X_STATE_FLICKER', 'mouth', 119, 120)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 19, 37), ('X_STATE_FLICKER', 'eye', 99, 100), ('X_STATE_FLICKER', 'mouth', 119, 120)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 19, 37), ('X_STATE_FLICKER', 'eye', 99, 100)] | [] |
| S114_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 80, 97)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 80, 97)] | [] |
| S115_flicker | [('X_STATE_FLICKER', 'mouth', 114, 114)] | [('X_STATE_FLICKER', 'eye', 20, 20), ('X_STATE_FLICKER', 'eye', 94, 94), ('X_STATE_FLICKER', 'mouth', 114, 114)] | [('X_STATE_FLICKER', 'eye', 20, 20), ('X_STATE_FLICKER', 'eye', 94, 94)] | [] |
| S116_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 25), ('X_STATE_FLICKER', 'eye', 69, 69), ('X_STATE_FLICKER', 'eye', 106, 107)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 25), ('X_STATE_FLICKER', 'eye', 69, 69), ('X_STATE_FLICKER', 'eye', 106, 107)] | [] |
| S117_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 102, 117), ('X_STATE_FLICKER', 'eye', 37, 38)] | [('X_STATE_FLICKER', 'eye', 37, 38), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 102, 117)] | [] |
| S118_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 26), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 49, 64)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 26), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 49, 64)] | [] |
| S119_flicker | [('X_STATE_FLICKER', 'mouth', 20, 20)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 25, 42), ('X_STATE_FLICKER', 'mouth', 20, 20)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 25, 42)] | [] |
| S120_flicker | [('X_STATE_FLICKER', 'mouth', 61, 62)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 36, 52), ('X_STATE_FLICKER', 'mouth', 61, 62)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 36, 52)] | [] |
| S121_none | [] | [] | [] | [] |
| S122_flicker | [('X_STATE_FLICKER', 'mouth', 123, 124)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 62, 79), ('X_STATE_FLICKER', 'eye', 105, 106), ('X_STATE_FLICKER', 'mouth', 123, 124)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 62, 79), ('X_STATE_FLICKER', 'eye', 105, 106)] | [] |
| S123_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 81, 98)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 81, 98)] | [] |
| S124_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 54, 71), ('X_STATE_FLICKER', 'eye', 18, 19)] | [('X_STATE_FLICKER', 'eye', 18, 19), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 54, 71)] | [] |
| S125_flicker | [('X_STATE_FLICKER', 'mouth', 107, 108)] | [('X_STATE_FLICKER', 'mouth', 107, 108)] | [] | [] |
| S126_none | [] | [] | [] | [] |
| S127_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 25)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 25)] | [] |
| S128_flicker | [('X_STATE_FLICKER', 'mouth', 130, 130)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 94, 109), ('X_STATE_FLICKER', 'mouth', 130, 130)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 94, 109)] | [] |
| S129_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 27)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 27)] | [] |
| S130_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 36, 52), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 115, 130)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 36, 52), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 115, 130)] | [] |
| S131_flicker | [('X_STATE_FLICKER', 'mouth', 92, 93)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 59, 77), ('X_STATE_FLICKER', 'mouth', 92, 93)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 59, 77)] | [] |
| S132_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 28), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 83, 98)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 28), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 83, 98)] | [] |
| S133_split | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 20, 42)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 20, 42)] | [] | [] |
| S134_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 51, 70)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 51, 70)] | [] |
| S135_none | [] | [] | [] | [] |
| S136_none | [] | [] | [] | [] |
| S137_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 44, 60)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 44, 60)] | [] |
| S138_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 109, 125), ('X_STATE_FLICKER', 'eye', 62, 63), ('X_STATE_FLICKER', 'eye', 90, 90)] | [('X_STATE_FLICKER', 'eye', 62, 63), ('X_STATE_FLICKER', 'eye', 90, 90), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 109, 125)] | [] |
| S139_flicker | [('X_STATE_FLICKER', 'mouth', 129, 129)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 27), ('X_STATE_FLICKER', 'eye', 105, 105), ('X_STATE_FLICKER', 'mouth', 129, 129)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 27), ('X_STATE_FLICKER', 'eye', 105, 105)] | [] |
| S140_split | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 89, 116)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 78, 116)] | [] | [] |
| S141_none | [] | [('X_STATE_FLICKER', 'eye', 37, 38)] | [('X_STATE_FLICKER', 'eye', 37, 38)] | [] |
| S142_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 45, 61), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 118, 137)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 45, 61), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 118, 137)] | [] |
| S143_flicker | [('X_STATE_FLICKER', 'mouth', 84, 84)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 21, 36), ('X_STATE_FLICKER', 'mouth', 84, 84)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 21, 36)] | [] |
| S144_none | [] | [] | [] | [] |
| S145_none | [] | [('X_STATE_FLICKER', 'eye', 62, 63)] | [('X_STATE_FLICKER', 'eye', 62, 63)] | [] |
| S146_none | [] | [] | [] | [] |
| S147_none | [] | [('X_STATE_FLICKER', 'eye', 29, 30)] | [('X_STATE_FLICKER', 'eye', 29, 30)] | [] |
| S148_flicker | [('X_STATE_FLICKER', 'mouth', 90, 90)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 58, 74), ('X_STATE_FLICKER', 'eye', 103, 103), ('X_STATE_FLICKER', 'mouth', 90, 90)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 58, 74), ('X_STATE_FLICKER', 'eye', 103, 103)] | [] |
| S149_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 92, 110), ('X_STATE_FLICKER', 'eye', 59, 59)] | [('X_STATE_FLICKER', 'eye', 59, 59), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 92, 110)] | [] |
| S150_flicker | [('X_STATE_FLICKER', 'mouth', 73, 73)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 53, 69), ('X_STATE_FLICKER', 'mouth', 73, 73)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 53, 69)] | [] |
| S151_flicker | [('X_STATE_FLICKER', 'mouth', 27, 27)] | [('X_STATE_FLICKER', 'eye', 50, 51), ('X_STATE_FLICKER', 'mouth', 27, 27)] | [('X_STATE_FLICKER', 'eye', 50, 51)] | [] |
| S152_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 104, 122)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 104, 122)] | [] |
| S153_none | [] | [('X_STATE_FLICKER', 'eye', 125, 125)] | [('X_STATE_FLICKER', 'eye', 125, 125)] | [] |
| S154_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 83, 98), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 112, 130)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 83, 98), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 112, 130)] | [] |
| S155_none | [] | [] | [] | [] |
| S156_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 28), ('X_STATE_FLICKER', 'eye', 46, 47)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 28), ('X_STATE_FLICKER', 'eye', 46, 47)] | [] |
| S157_flicker | [('X_STATE_FLICKER', 'mouth', 104, 105)] | [('X_STATE_FLICKER', 'eye', 89, 90), ('X_STATE_FLICKER', 'mouth', 104, 105)] | [('X_STATE_FLICKER', 'eye', 89, 90)] | [] |
| S158_none | [] | [] | [] | [] |
| S159_none | [] | [] | [] | [] |
| S160_split | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 74, 100)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 60, 100)] | [] | [] |
| S161_none | [] | [] | [] | [] |
| S162_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 50, 66)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 50, 66)] | [] |
| S163_flicker | [('X_STATE_FLICKER', 'mouth', 135, 135)] | [('X_STATE_FLICKER', 'mouth', 135, 135)] | [] | [] |
| S164_flicker | [('X_STATE_FLICKER', 'mouth', 74, 75)] | [('X_STATE_FLICKER', 'mouth', 74, 75)] | [] | [] |
| S165_none | [] | [] | [] | [] |
| S166_flicker | [('X_STATE_FLICKER', 'mouth', 41, 42)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 65, 80), ('X_STATE_FLICKER', 'eye', 16, 17), ('X_STATE_FLICKER', 'mouth', 41, 42)] | [('X_STATE_FLICKER', 'eye', 16, 17), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 65, 80)] | [] |
| S167_none | [] | [] | [] | [] |
| S168_split | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 81, 103)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 81, 103)] | [] | [] |
| S169_flicker | [('X_STATE_FLICKER', 'mouth', 123, 123)] | [('X_STATE_FLICKER', 'eye', 97, 97), ('X_STATE_FLICKER', 'mouth', 123, 123)] | [('X_STATE_FLICKER', 'eye', 97, 97)] | [] |
| S170_split | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 66, 87)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 29), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 52, 87)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 29)] | [] |
| S171_flicker | [('X_STATE_FLICKER', 'mouth', 52, 52)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 26), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 98, 114), ('X_STATE_FLICKER', 'mouth', 52, 52)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 26), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 98, 114)] | [] |
| S172_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 59, 79)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 59, 79)] | [] |
| S173_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 87, 103), ('X_STATE_FLICKER', 'eye', 16, 16)] | [('X_STATE_FLICKER', 'eye', 16, 16), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 87, 103)] | [] |
| S174_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 35, 55)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 35, 55)] | [] |
| S175_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 25), ('X_STATE_FLICKER', 'eye', 97, 97)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 25), ('X_STATE_FLICKER', 'eye', 97, 97)] | [] |
| S176_flicker | [('X_STATE_FLICKER', 'mouth', 86, 86)] | [('X_STATE_FLICKER', 'mouth', 86, 86)] | [] | [] |
| S177_flicker | [('X_STATE_FLICKER', 'mouth', 129, 130)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 30, 46), ('X_STATE_FLICKER', 'mouth', 129, 130)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 30, 46)] | [] |
| S178_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 63, 79), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 110, 126)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 63, 79), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 110, 126)] | [] |
| S179_flicker | [('X_STATE_FLICKER', 'mouth', 37, 38)] | [('X_STATE_FLICKER', 'mouth', 37, 38)] | [] | [] |
| S180_flicker | [('X_STATE_FLICKER', 'mouth', 118, 119)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 26), ('X_STATE_FLICKER', 'mouth', 118, 119)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 26)] | [] |
| S181_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 28)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 28)] | [] |
| S182_flicker | [('X_STATE_FLICKER', 'mouth', 125, 125)] | [('X_STATE_FLICKER', 'mouth', 125, 125)] | [] | [] |
| S183_none | [] | [] | [] | [] |
| S184_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 28), ('X_STATE_FLICKER', 'eye', 50, 50)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 28), ('X_STATE_FLICKER', 'eye', 50, 50)] | [] |
| S185_flicker | [('X_STATE_FLICKER', 'mouth', 127, 128)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 28), ('X_STATE_FLICKER', 'mouth', 127, 128)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 28)] | [] |
| S186_flicker | [('X_STATE_FLICKER', 'mouth', 106, 107)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 71, 86), ('X_STATE_FLICKER', 'mouth', 106, 107)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 71, 86)] | [] |
| S187_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 72, 89), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 109, 125)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 72, 89), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 109, 125)] | [] |
| S188_none | [] | [] | [] | [] |
| S189_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 71, 89)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 71, 89)] | [] |
| S190_split | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 59, 81)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 59, 81)] | [] | [] |
| S191_flicker | [('X_STATE_FLICKER', 'mouth', 12, 13)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 24, 42), ('X_STATE_FLICKER', 'mouth', 12, 13)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 24, 42)] | [] |
| S192_flicker | [('X_STATE_FLICKER', 'mouth', 19, 20)] | [('X_STATE_FLICKER', 'mouth', 19, 20)] | [] | [] |
| S193_none | [] | [] | [] | [] |
| S194_flicker | [('X_STATE_FLICKER', 'mouth', 36, 37)] | [('X_STATE_FLICKER', 'mouth', 36, 37)] | [] | [] |
| S195_none | [] | [] | [] | [] |
| S196_none | [] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 26), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 112, 131), ('X_STATE_FLICKER', 'eye', 99, 99)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 26), ('X_STATE_FLICKER', 'eye', 99, 99), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 112, 131)] | [] |
| S197_flicker | [('X_STATE_FLICKER', 'mouth', 5, 6)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 25), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 98, 114), ('X_STATE_FLICKER', 'mouth', 5, 6)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 10, 25), ('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 98, 114)] | [] |
| S198_none | [] | [('X_STATE_FLICKER', 'eye', 97, 97)] | [('X_STATE_FLICKER', 'eye', 97, 97)] | [] |
| S199_flicker | [('X_STATE_FLICKER', 'mouth', 27, 27)] | [('X_STATE_FLICKER', 'mouth', 27, 27)] | [] | [] |
