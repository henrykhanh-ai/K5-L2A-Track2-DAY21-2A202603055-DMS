# Synthetic evaluation (NOT group data)

Cases: 221

| Scope | TP | FP | FN | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|
| overall | 93 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| X_EVENT_GAP_SPLIT | 13 | 0 | 0 | 1.000 | 1.000 | 1.000 |
| X_STATE_FLICKER | 80 | 0 | 0 | 1.000 | 1.000 | 1.000 |

Baseline checker flags on the expected intervals: 3/93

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
| S000_flicker | [('X_STATE_FLICKER', 'mouth', 131, 131)] | [('X_STATE_FLICKER', 'mouth', 131, 131)] | [] | [] |
| S001_flicker | [('X_STATE_FLICKER', 'mouth', 59, 60)] | [('X_STATE_FLICKER', 'mouth', 59, 60)] | [] | [] |
| S002_none | [] | [] | [] | [] |
| S003_none | [] | [] | [] | [] |
| S004_none | [] | [] | [] | [] |
| S005_none | [] | [] | [] | [] |
| S006_flicker | [('X_STATE_FLICKER', 'mouth', 63, 64)] | [('X_STATE_FLICKER', 'mouth', 63, 64)] | [] | [] |
| S007_none | [] | [] | [] | [] |
| S008_none | [] | [] | [] | [] |
| S009_none | [] | [] | [] | [] |
| S010_none | [] | [] | [] | [] |
| S011_none | [] | [] | [] | [] |
| S012_none | [] | [] | [] | [] |
| S013_flicker | [('X_STATE_FLICKER', 'mouth', 74, 74)] | [('X_STATE_FLICKER', 'mouth', 74, 74)] | [] | [] |
| S014_none | [] | [] | [] | [] |
| S015_none | [] | [] | [] | [] |
| S016_flicker | [('X_STATE_FLICKER', 'mouth', 51, 52)] | [('X_STATE_FLICKER', 'mouth', 51, 52)] | [] | [] |
| S017_none | [] | [] | [] | [] |
| S018_flicker | [('X_STATE_FLICKER', 'mouth', 17, 18)] | [('X_STATE_FLICKER', 'mouth', 17, 18)] | [] | [] |
| S019_none | [] | [] | [] | [] |
| S020_flicker | [('X_STATE_FLICKER', 'mouth', 31, 31)] | [('X_STATE_FLICKER', 'mouth', 31, 31)] | [] | [] |
| S021_none | [] | [] | [] | [] |
| S022_split | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 53, 76)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 40, 76)] | [] | [] |
| S023_flicker | [('X_STATE_FLICKER', 'mouth', 9, 9)] | [('X_STATE_FLICKER', 'mouth', 9, 9)] | [] | [] |
| S024_none | [] | [] | [] | [] |
| S025_none | [] | [] | [] | [] |
| S026_none | [] | [] | [] | [] |
| S027_flicker | [('X_STATE_FLICKER', 'mouth', 25, 26)] | [('X_STATE_FLICKER', 'mouth', 25, 26)] | [] | [] |
| S028_flicker | [('X_STATE_FLICKER', 'mouth', 90, 91)] | [('X_STATE_FLICKER', 'mouth', 90, 91)] | [] | [] |
| S029_none | [] | [] | [] | [] |
| S030_none | [] | [] | [] | [] |
| S031_flicker | [('X_STATE_FLICKER', 'mouth', 97, 97)] | [('X_STATE_FLICKER', 'mouth', 97, 97)] | [] | [] |
| S032_flicker | [('X_STATE_FLICKER', 'mouth', 73, 74)] | [('X_STATE_FLICKER', 'mouth', 73, 74)] | [] | [] |
| S033_none | [] | [] | [] | [] |
| S034_flicker | [('X_STATE_FLICKER', 'mouth', 103, 104)] | [('X_STATE_FLICKER', 'mouth', 103, 104)] | [] | [] |
| S035_flicker | [('X_STATE_FLICKER', 'mouth', 20, 20)] | [('X_STATE_FLICKER', 'mouth', 20, 20)] | [] | [] |
| S036_flicker | [('X_STATE_FLICKER', 'mouth', 95, 96)] | [('X_STATE_FLICKER', 'mouth', 95, 96)] | [] | [] |
| S037_none | [] | [] | [] | [] |
| S038_flicker | [('X_STATE_FLICKER', 'mouth', 110, 110)] | [('X_STATE_FLICKER', 'mouth', 110, 110)] | [] | [] |
| S039_none | [] | [] | [] | [] |
| S040_none | [] | [] | [] | [] |
| S041_flicker | [('X_STATE_FLICKER', 'mouth', 37, 38)] | [('X_STATE_FLICKER', 'mouth', 37, 38)] | [] | [] |
| S042_none | [] | [] | [] | [] |
| S043_none | [] | [] | [] | [] |
| S044_flicker | [('X_STATE_FLICKER', 'mouth', 67, 68)] | [('X_STATE_FLICKER', 'mouth', 67, 68)] | [] | [] |
| S045_flicker | [('X_STATE_FLICKER', 'mouth', 102, 103)] | [('X_STATE_FLICKER', 'mouth', 102, 103)] | [] | [] |
| S046_none | [] | [] | [] | [] |
| S047_flicker | [('X_STATE_FLICKER', 'mouth', 124, 125)] | [('X_STATE_FLICKER', 'mouth', 124, 125)] | [] | [] |
| S048_split | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 75, 103)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 42, 103)] | [] | [] |
| S049_split | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 61, 86)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 61, 86)] | [] | [] |
| S050_none | [] | [] | [] | [] |
| S051_none | [] | [] | [] | [] |
| S052_flicker | [('X_STATE_FLICKER', 'mouth', 104, 105)] | [('X_STATE_FLICKER', 'mouth', 104, 105)] | [] | [] |
| S053_none | [] | [] | [] | [] |
| S054_none | [] | [] | [] | [] |
| S055_none | [] | [] | [] | [] |
| S056_flicker | [('X_STATE_FLICKER', 'mouth', 38, 39)] | [('X_STATE_FLICKER', 'mouth', 38, 39)] | [] | [] |
| S057_split | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 66, 95)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 54, 95)] | [] | [] |
| S058_none | [] | [] | [] | [] |
| S059_none | [] | [] | [] | [] |
| S060_flicker | [('X_STATE_FLICKER', 'mouth', 79, 79)] | [('X_STATE_FLICKER', 'mouth', 79, 79)] | [] | [] |
| S061_flicker | [('X_STATE_FLICKER', 'mouth', 115, 116)] | [('X_STATE_FLICKER', 'mouth', 115, 116)] | [] | [] |
| S062_none | [] | [] | [] | [] |
| S063_flicker | [('X_STATE_FLICKER', 'mouth', 97, 98)] | [('X_STATE_FLICKER', 'mouth', 97, 98)] | [] | [] |
| S064_none | [] | [] | [] | [] |
| S065_none | [] | [] | [] | [] |
| S066_flicker | [('X_STATE_FLICKER', 'mouth', 28, 28)] | [('X_STATE_FLICKER', 'mouth', 28, 28)] | [] | [] |
| S067_none | [] | [] | [] | [] |
| S068_none | [] | [] | [] | [] |
| S069_flicker | [('X_STATE_FLICKER', 'mouth', 44, 44)] | [('X_STATE_FLICKER', 'mouth', 44, 44)] | [] | [] |
| S070_flicker | [('X_STATE_FLICKER', 'mouth', 22, 22)] | [('X_STATE_FLICKER', 'mouth', 22, 22)] | [] | [] |
| S071_flicker | [('X_STATE_FLICKER', 'mouth', 134, 135)] | [('X_STATE_FLICKER', 'mouth', 134, 135)] | [] | [] |
| S072_none | [] | [] | [] | [] |
| S073_none | [] | [] | [] | [] |
| S074_none | [] | [] | [] | [] |
| S075_flicker | [('X_STATE_FLICKER', 'mouth', 83, 84)] | [('X_STATE_FLICKER', 'mouth', 83, 84)] | [] | [] |
| S076_none | [] | [] | [] | [] |
| S077_none | [] | [] | [] | [] |
| S078_none | [] | [] | [] | [] |
| S079_none | [] | [] | [] | [] |
| S080_flicker | [('X_STATE_FLICKER', 'mouth', 118, 119)] | [('X_STATE_FLICKER', 'mouth', 118, 119)] | [] | [] |
| S081_none | [] | [] | [] | [] |
| S082_flicker | [('X_STATE_FLICKER', 'mouth', 33, 34)] | [('X_STATE_FLICKER', 'mouth', 33, 34)] | [] | [] |
| S083_none | [] | [] | [] | [] |
| S084_none | [] | [] | [] | [] |
| S085_none | [] | [] | [] | [] |
| S086_flicker | [('X_STATE_FLICKER', 'mouth', 6, 6)] | [('X_STATE_FLICKER', 'mouth', 6, 6)] | [] | [] |
| S087_none | [] | [] | [] | [] |
| S088_none | [] | [] | [] | [] |
| S089_flicker | [('X_STATE_FLICKER', 'mouth', 59, 59)] | [('X_STATE_FLICKER', 'mouth', 59, 59)] | [] | [] |
| S090_none | [] | [] | [] | [] |
| S091_flicker | [('X_STATE_FLICKER', 'mouth', 65, 66)] | [('X_STATE_FLICKER', 'mouth', 65, 66)] | [] | [] |
| S092_none | [] | [] | [] | [] |
| S093_flicker | [('X_STATE_FLICKER', 'mouth', 133, 134)] | [('X_STATE_FLICKER', 'mouth', 133, 134)] | [] | [] |
| S094_split | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 86, 106)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 86, 106)] | [] | [] |
| S095_flicker | [('X_STATE_FLICKER', 'mouth', 108, 108)] | [('X_STATE_FLICKER', 'mouth', 108, 108)] | [] | [] |
| S096_none | [] | [] | [] | [] |
| S097_none | [] | [] | [] | [] |
| S098_flicker | [('X_STATE_FLICKER', 'mouth', 6, 6)] | [('X_STATE_FLICKER', 'mouth', 6, 6)] | [] | [] |
| S099_flicker | [('X_STATE_FLICKER', 'mouth', 50, 51)] | [('X_STATE_FLICKER', 'mouth', 50, 51)] | [] | [] |
| S100_none | [] | [] | [] | [] |
| S101_none | [] | [] | [] | [] |
| S102_none | [] | [] | [] | [] |
| S103_flicker | [('X_STATE_FLICKER', 'mouth', 83, 83)] | [('X_STATE_FLICKER', 'mouth', 83, 83)] | [] | [] |
| S104_none | [] | [] | [] | [] |
| S105_none | [] | [] | [] | [] |
| S106_flicker | [('X_STATE_FLICKER', 'mouth', 135, 136)] | [('X_STATE_FLICKER', 'mouth', 135, 136)] | [] | [] |
| S107_none | [] | [] | [] | [] |
| S108_none | [] | [] | [] | [] |
| S109_none | [] | [] | [] | [] |
| S110_none | [] | [] | [] | [] |
| S111_none | [] | [] | [] | [] |
| S112_flicker | [('X_STATE_FLICKER', 'mouth', 80, 80)] | [('X_STATE_FLICKER', 'mouth', 80, 80)] | [] | [] |
| S113_flicker | [('X_STATE_FLICKER', 'mouth', 135, 135)] | [('X_STATE_FLICKER', 'mouth', 135, 135)] | [] | [] |
| S114_flicker | [('X_STATE_FLICKER', 'mouth', 84, 84)] | [('X_STATE_FLICKER', 'mouth', 84, 84)] | [] | [] |
| S115_none | [] | [] | [] | [] |
| S116_flicker | [('X_STATE_FLICKER', 'mouth', 29, 30)] | [('X_STATE_FLICKER', 'mouth', 29, 30)] | [] | [] |
| S117_none | [] | [] | [] | [] |
| S118_none | [] | [] | [] | [] |
| S119_none | [] | [] | [] | [] |
| S120_none | [] | [] | [] | [] |
| S121_none | [] | [] | [] | [] |
| S122_none | [] | [] | [] | [] |
| S123_flicker | [('X_STATE_FLICKER', 'mouth', 73, 73)] | [('X_STATE_FLICKER', 'mouth', 73, 73)] | [] | [] |
| S124_none | [] | [] | [] | [] |
| S125_none | [] | [] | [] | [] |
| S126_flicker | [('X_STATE_FLICKER', 'mouth', 134, 134)] | [('X_STATE_FLICKER', 'mouth', 134, 134)] | [] | [] |
| S127_none | [] | [] | [] | [] |
| S128_none | [] | [] | [] | [] |
| S129_split | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 73, 91)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 59, 91)] | [] | [] |
| S130_none | [] | [] | [] | [] |
| S131_flicker | [('X_STATE_FLICKER', 'mouth', 82, 82)] | [('X_STATE_FLICKER', 'mouth', 82, 82)] | [] | [] |
| S132_flicker | [('X_STATE_FLICKER', 'mouth', 127, 127)] | [('X_STATE_FLICKER', 'mouth', 127, 127)] | [] | [] |
| S133_none | [] | [] | [] | [] |
| S134_none | [] | [] | [] | [] |
| S135_none | [] | [] | [] | [] |
| S136_none | [] | [] | [] | [] |
| S137_none | [] | [] | [] | [] |
| S138_split | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 61, 86)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 61, 86)] | [] | [] |
| S139_none | [] | [] | [] | [] |
| S140_flicker | [('X_STATE_FLICKER', 'mouth', 90, 90)] | [('X_STATE_FLICKER', 'mouth', 90, 90)] | [] | [] |
| S141_flicker | [('X_STATE_FLICKER', 'mouth', 32, 32)] | [('X_STATE_FLICKER', 'mouth', 32, 32)] | [] | [] |
| S142_flicker | [('X_STATE_FLICKER', 'mouth', 81, 82)] | [('X_STATE_FLICKER', 'mouth', 81, 82)] | [] | [] |
| S143_none | [] | [] | [] | [] |
| S144_none | [] | [] | [] | [] |
| S145_none | [] | [] | [] | [] |
| S146_none | [] | [] | [] | [] |
| S147_flicker | [('X_STATE_FLICKER', 'mouth', 76, 76)] | [('X_STATE_FLICKER', 'mouth', 76, 76)] | [] | [] |
| S148_none | [] | [] | [] | [] |
| S149_none | [] | [] | [] | [] |
| S150_flicker | [('X_STATE_FLICKER', 'mouth', 5, 5)] | [('X_STATE_FLICKER', 'mouth', 5, 5)] | [] | [] |
| S151_none | [] | [] | [] | [] |
| S152_flicker | [('X_STATE_FLICKER', 'mouth', 5, 5)] | [('X_STATE_FLICKER', 'mouth', 5, 5)] | [] | [] |
| S153_none | [] | [] | [] | [] |
| S154_none | [] | [] | [] | [] |
| S155_flicker | [('X_STATE_FLICKER', 'mouth', 127, 127)] | [('X_STATE_FLICKER', 'mouth', 127, 127)] | [] | [] |
| S156_none | [] | [] | [] | [] |
| S157_flicker | [('X_STATE_FLICKER', 'mouth', 31, 32)] | [('X_STATE_FLICKER', 'mouth', 31, 32)] | [] | [] |
| S158_none | [] | [] | [] | [] |
| S159_flicker | [('X_STATE_FLICKER', 'mouth', 56, 57)] | [('X_STATE_FLICKER', 'mouth', 56, 57)] | [] | [] |
| S160_flicker | [('X_STATE_FLICKER', 'mouth', 50, 50)] | [('X_STATE_FLICKER', 'mouth', 50, 50)] | [] | [] |
| S161_flicker | [('X_STATE_FLICKER', 'mouth', 18, 18)] | [('X_STATE_FLICKER', 'mouth', 18, 18)] | [] | [] |
| S162_none | [] | [] | [] | [] |
| S163_split | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 77, 106)] | [('X_EVENT_GAP_SPLIT', 'eyes_closed_event', 68, 106)] | [] | [] |
| S164_none | [] | [] | [] | [] |
| S165_none | [] | [] | [] | [] |
| S166_none | [] | [] | [] | [] |
| S167_none | [] | [] | [] | [] |
| S168_none | [] | [] | [] | [] |
| S169_none | [] | [] | [] | [] |
| S170_none | [] | [] | [] | [] |
| S171_none | [] | [] | [] | [] |
| S172_flicker | [('X_STATE_FLICKER', 'mouth', 107, 108)] | [('X_STATE_FLICKER', 'mouth', 107, 108)] | [] | [] |
| S173_flicker | [('X_STATE_FLICKER', 'mouth', 85, 86)] | [('X_STATE_FLICKER', 'mouth', 85, 86)] | [] | [] |
| S174_flicker | [('X_STATE_FLICKER', 'mouth', 135, 135)] | [('X_STATE_FLICKER', 'mouth', 135, 135)] | [] | [] |
| S175_flicker | [('X_STATE_FLICKER', 'mouth', 65, 65)] | [('X_STATE_FLICKER', 'mouth', 65, 65)] | [] | [] |
| S176_none | [] | [] | [] | [] |
| S177_none | [] | [] | [] | [] |
| S178_flicker | [('X_STATE_FLICKER', 'mouth', 128, 128)] | [('X_STATE_FLICKER', 'mouth', 128, 128)] | [] | [] |
| S179_none | [] | [] | [] | [] |
| S180_none | [] | [] | [] | [] |
| S181_flicker | [('X_STATE_FLICKER', 'mouth', 86, 86)] | [('X_STATE_FLICKER', 'mouth', 86, 86)] | [] | [] |
| S182_flicker | [('X_STATE_FLICKER', 'mouth', 129, 130)] | [('X_STATE_FLICKER', 'mouth', 129, 130)] | [] | [] |
| S183_none | [] | [] | [] | [] |
| S184_flicker | [('X_STATE_FLICKER', 'mouth', 71, 71)] | [('X_STATE_FLICKER', 'mouth', 71, 71)] | [] | [] |
| S185_none | [] | [] | [] | [] |
| S186_none | [] | [] | [] | [] |
| S187_none | [] | [] | [] | [] |
| S188_none | [] | [] | [] | [] |
| S189_none | [] | [] | [] | [] |
| S190_none | [] | [] | [] | [] |
| S191_none | [] | [] | [] | [] |
| S192_flicker | [('X_STATE_FLICKER', 'mouth', 53, 54)] | [('X_STATE_FLICKER', 'mouth', 53, 54)] | [] | [] |
| S193_flicker | [('X_STATE_FLICKER', 'mouth', 40, 41)] | [('X_STATE_FLICKER', 'mouth', 40, 41)] | [] | [] |
| S194_flicker | [('X_STATE_FLICKER', 'mouth', 49, 50)] | [('X_STATE_FLICKER', 'mouth', 49, 50)] | [] | [] |
| S195_flicker | [('X_STATE_FLICKER', 'mouth', 41, 41)] | [('X_STATE_FLICKER', 'mouth', 41, 41)] | [] | [] |
| S196_flicker | [('X_STATE_FLICKER', 'mouth', 102, 102)] | [('X_STATE_FLICKER', 'mouth', 102, 102)] | [] | [] |
| S197_flicker | [('X_STATE_FLICKER', 'mouth', 134, 135)] | [('X_STATE_FLICKER', 'mouth', 134, 135)] | [] | [] |
| S198_none | [] | [] | [] | [] |
| S199_flicker | [('X_STATE_FLICKER', 'mouth', 56, 56)] | [('X_STATE_FLICKER', 'mouth', 56, 56)] | [] | [] |
