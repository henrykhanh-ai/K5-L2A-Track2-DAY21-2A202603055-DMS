# Bonus B (X_STATE_FLICKER, X_EVENT_GAP_SPLIT) trên work/after của Quân (T09) – kết quả thật
Nguồn: T09_after_handoff.zip, SHA256 `eb7eb637fa6b67501a2b43bc54f8e64156556dea7eab39f31cd4f4f100c6d5c4`. annotation_version trong reports/after/issues.csv: 003231cc83ab, 47fa5771c4e2, 56c6655b7854, 85b43a0c3d3b, cf00383fb358, fa513af340a4.
Code: repo Day 21, nhánh loan/bonus-b-temporal, commit 6ebded5 (PR #1), tham số mặc định (max_flicker=2, gap_tol=3), không chỉnh sau khi xem dữ liệu. Exit code 0.

## Kết quả checker: 0 flag (c1: 0, c2: 0, c3: 0; X_STATE_FLICKER: 0, X_EVENT_GAP_SPLIT: 0)
Dữ liệu đúng bàn giao: 3 clip x 480 = 1.440 state frame (1.432 visible), 4 event, 600 điểm landmark. 7 flag trong reports/after/issues.csv (6 VISIBILITY_MIN, 1 EVENT_DURATION) là của checker gốc, KHÔNG phải Bonus B.
Vì không có flag nên chưa có gì để gán TP/FP. 0 flag có nghĩa "checker không báo", KHÔNG chứng minh clip không có lỗi thời gian: cần reviewer rà độc lập để tìm FN.

## Việc reviewer (Quân: c1; Khánh: c2, c3)
1. Rà độc lập toàn bộ 480 frame clip mình phụ trách (mắt, miệng, head, gaze; event yawn/eyes_closed/phone) TRƯỚC khi xem checker. Không coi review_log.csv của checker gốc là ground truth.
2. Hai loại lỗi cần tìm: (a) flicker: trạng thái đổi 1–2 frame rồi quay lại giá trị cũ, nhiều khả năng gán nhầm; (b) gap_split: một sự kiện bị cắt thành hai đoạn bởi khe 1–3 frame quan sát được, đoạn gộp đủ ngưỡng (nhắm mắt ≥16, ngáp/điện thoại ≥30 frame) nhưng từng đoạn thì không.
3. Ghi mỗi lỗi một dòng vào independent_ground_truth_*.csv (clip_id, kind=flicker|gap_split, field, frame_start, frame_end, reviewer, evidence_ref, reason). Không có lỗi: ghi rõ "rà đủ 480 frame, 0 lỗi" vào reason của một dòng ghi chú hoặc nhắn Loan.
4. Nếu chỉ rà một phần phạm vi, ghi rõ khoảng frame đã rà; chỉ số recall chỉ áp dụng cho phần đó.
5. evidence_ref/URL CVAT do reviewer điền; Loan chưa tạo URL vì chưa xác minh task/job của c1, c2.

## Chưa đánh giá được
TP, FP, FN, Precision, Recall, F1: N/A cho tới khi có ground truth độc lập. Không dùng số synthetic thay thế.
