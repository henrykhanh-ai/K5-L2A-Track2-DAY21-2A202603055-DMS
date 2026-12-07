# Bonus B — cơ sở tài liệu (Research notes)

Trạng thái xác minh: mỗi nguồn dưới đây đã được **tìm thấy và đối chiếu tiêu đề/tác giả/năm/URL bằng tìm kiếm web ngày 2026-12-07**.
Tôi **chưa đọc toàn văn** các nguồn; mọi nhận định chỉ dựa vào phần tóm tắt xác minh được. Phần "Ý nghĩa cho module" là suy luận của nhóm, không phải kết luận của tác giả.

| # | Nguồn | Xác minh được | Ý nghĩa cho module |
|---|---|---|---|
| 1 | T. Soukupová, J. Čech, *Real-Time Eye Blink Detection using Facial Landmarks*, 21st Computer Vision Winter Workshop (CVWW), Rimske Toplice, 2016. https://vision.fe.uni-lj.si/cvww2016/proceedings/papers/05.pdf (bản sao: https://cmp.felk.cvut.cz/ftp/articles/cech/Soukupova-CVWW-2016.pdf) | định nghĩa EAR từ landmark; một EAR của riêng một frame dao động vì nhiều nguyên nhân ngoài chớp mắt, nên tác giả dùng cửa sổ thời gian dài hơn | cơ sở cho việc không kết luận từ **một frame**: một giá trị trạng thái cô lập 1–2 frame là đáng nghi (`X_STATE_FLICKER`). Module **không tính EAR**; nó chỉ đọc nhãn `eye` đã gán |
| 2 | D. F. Dinges, M. M. Mallis, G. Maislin, J. W. Powell IV, *Evaluation of Techniques for Ocular Measurement as an Index of Fatigue and the Basis for Alertness Management*, NHTSA DOT HS 808 762, 1998; tóm tắt FHWA tech brief MCRT-98-006 "PERCLOS: A Valid Psychophysiological Measure of Alertness as Assessed by Psychomotor Vigilance". https://rosap.ntl.bts.gov/view/dot/113 | PERCLOS = tỉ lệ thời gian mí mắt khép ≥80 %; PERCLOS có tương quan cao với lỗi PVT trong nghiên cứu | khớp ngưỡng "closed ≥80 %" của guideline §4.1. Module **không tính PERCLOS** và không diễn giải clip 16 s như PERCLOS theo cửa sổ chuẩn (STUDENT_LAB §8 hướng C yêu cầu như vậy). Ghi chú: tìm kiếm không thấy "Grace" trong danh sách tác giả báo cáo 1998 — đừng ghi tác giả này |
| 3 | T. Abe, *PERCLOS-based technologies for detecting drowsiness: current evidence and future directions*, Sleep Advances, 2023. https://pmc.ncbi.nlm.nih.gov/articles/PMC10108649/ | review: cần chuẩn hóa định nghĩa PERCLOS; PERCLOS một mình có thể chưa đủ nhạy; có thể kém tin cậy hơn trong lái xe thật | cảnh báo giới hạn khi dùng chỉ số mức đoạn; củng cố quyết định chỉ gắn cờ "đề nghị review", không kết luận |
| 4 | Adjusting eye aspect ratio for strong eye blink detection based on facial landmarks (PeerJ CS / PMC9044337). https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9044337/ | tồn tại (tiêu đề xác minh qua tìm kiếm); nội dung chưa đọc | tham khảo thêm về độ nhạy của EAR; chưa dùng làm căn cứ |
| 5 | R. Ghoddoosian, M. Galib, V. Athitsos, *A Realistic Dataset and Baseline Temporal Model for Early Drowsiness Detection*, 2019. https://arxiv.org/abs/1904.07312 | tồn tại (tiêu đề xác minh); tác giả/năm theo trí nhớ của tôi, cần kiểm lại trước khi nộp | bối cảnh mô hình hóa thời gian trong phát hiện buồn ngủ; chưa dùng làm căn cứ |
| 6 | Survey and Synthesis of State of the Art in Driver Monitoring, Sensors 2021, https://doi.org/10.3390/s21165558 | tồn tại (DOI xác minh qua tìm kiếm) | bối cảnh DMS; chưa dùng làm căn cứ |

## Một nhận xét liên quan trực tiếp tới ca mơ hồ
Một bài sau này (xem kết quả tìm kiếm ngày 2026-12-07; tôi chưa mở bài đó nên không trích tên) nhận xét phương pháp Soukupová–Čech thường gộp các lần chớp nhanh liên tiếp thành một.
Điều này chỉ gợi ý rằng "mở lại 1–3 frame giữa hai lần nhắm" khó tách bằng EAR; **không** chứng minh nhãn người gán nào đúng. Do đó sensitivity analysis trình bày kết quả dưới cả hai giả định (A/B/C) thay vì chọn một.

## Cái module KHÔNG làm
Không tính EAR, không tính PERCLOS, không xem ảnh/video; chỉ đọc `states.csv` đã chuẩn hóa. Mọi số trong `results/` là **synthetic**.
