# Báo cáo Day 21 · DMS — Nhóm g01

> **Bản cuối 2026-12-07 20:30.** Số liệu §4–§5 là lượt chạy cuối sau phân xử T24, tái lập từ các ZIP trong `exports/`.

## 1. Phạm vi và nguồn

- 3 clip tổng hợp `g01-c1/c2/c3` (480 frame, 30 fps, 640×480, CC0-synthetic) và 3 ảnh thật LaPa `g01-c1r/c2r/c3r`
  (giấy phép giảng dạy phi thương mại; ảnh không nằm trong repo).
- Mỗi clip: 1 task state (track `face_state`) + 1 task landmark (3 ảnh tổng hợp + 1 ảnh LaPa, 50 điểm / 7 cụm).
- c1 được gán độc lập lần hai (`-r2`, 3 ảnh tổng hợp) để đo đồng thuận.

## 2. Ca khó và cách xử lý

| Clip | Ca khó | Cách xử lý theo guideline |
|---|---|---|
| c1 | Một mắt nhắm, mắt kia hé (140–147) | `eye=unknown` + `review_reason=asymmetric`, bật `can_review` (§4.1). |
| c1 | Mắt nhắm đúng 16 frame (278–293) | Đạt ngưỡng `> 0,5 s` (≥ 16 frame): `eyes_closed_event=true` tại 278, `false` tại 294. |
| c1 | Ngáp 29 frame (331–359) | Dưới ngưỡng 30 frame: `mouth=yawn` nhưng `yawn_event=false`; không kéo dài biên cho đủ ngưỡng. |
| c1 | Mắt nhắm 12 frame chạm cuối clip (468–479) | Before để `false` (`EVENT_STATE_CONFLICT`, An xác nhận lỗi thật). After: `eyes_closed_event=true` tại 468 + `review_reason=partial_event` + `can_review` (§4.2); công cụ ghi event `pending` (cờ `EVENT_DURATION`, An chấp nhận `accepted_pending`, không tính là positive). |
| c1 | Mắt nhắm đúng 16 frame (18–33) | Before để event `unknown`. After: `true` tại 18, `false` tại 34 (đủ ngưỡng ≥ 16 frame). |
| c1 | Mắt trái `open`, mắt phải `half` nhưng `eye=open` (148–189) | `EYE_AGGREGATE_MISMATCH`. Reviewer xem video thấy hai mắt cùng mở nên sửa `eye_right=open` (giữ `eye=open`), thay vì đổi `eye` sang `half`. |
| c1r | Mặt nghiêng (LaPa): mắt phải khuất hoàn toàn | Cả cụm `matphai` `outside` + `visibility_reason=pose` (mất căn cứ); điểm nào còn căn cứ ước lượng thì để `occluded` (§4.3). |
| c3 | Khẩu trang (state 70–99, 349–381; ảnh f00095) | `mouth=occluded`, `yawn_event=unknown`, `review_reason=occlusion`; trên ảnh: môi ngoài/trong `outside` + `mask`, chóp mũi `occluded` + `mask`. |
| c3 | Tay che mắt trái (164–177; ảnh f00170) | `eye_left=occluded` → `eye=occluded`, `eyes_closed_event=unknown`; trên ảnh cụm `mattrai` `occluded` + `hand` (cờ `VISIBILITY_MIN`; reviewer An quyết định `false_positive`: còn thấy viền tròng kính và lông mày để ước lượng). |
| c3 | Kính râm (217–246; ảnh f00217) | Hai mắt `occluded`, event mắt `unknown`; trên ảnh hai cụm mắt `outside` + `sunglasses`. |
| c3 | Mắt nhắm 15 frame (15–29) | 15 frame = 0,5 s chưa đủ ngưỡng: `eyes_closed_event=false`. |
| c3 | Ngáp đúng 30 frame (282–311) | Đạt ngưỡng ≥ 1 s: `yawn_event=true` tại 282, `false` tại 312. |
| c2 | Tài xế ra khỏi khung hình (118–125, 8 frame) | Track `outside` cho đoạn này; `normalize` ghi mọi trường và event `unknown`, không nối event qua đoạn vắng mặt (§4.1, §4.2). |
| c2 | Nhắm mắt hẳn 4 frame (334–337): không còn thấy hướng nhìn | `gaze=unknown` + `review_reason=other` + `can_review`, không đoán `road`; frame `half` hai bên vẫn thấy tròng đen nên giữ `road`. `eyes_closed_event=false` (4 < 16). |
| c2 | Cúi nhìn điện thoại 29 frame (267–295), sát ngưỡng 30 | `gaze=phone`, `head=down`, nhưng `phone_event=false` (29 < 30); biên đếm lại trên video, frame 296 đã nhìn thẳng. |
| c2 | Điện thoại hiện lên nhưng tài xế nhìn đường (20–30); cúi đầu khi không có điện thoại (55–79) | 20–30: `gaze=road`; 55–79: `head=down`, `gaze=other`. Chỉ gán `phone` khi thấy rõ đang nhìn điện thoại (§4.1). |
| c2 | Nhìn xuống 24 frame (376–399; tròng đen dịch xuống, đầu vẫn `front`), không thấy vật bị nhìn | `gaze=other` + `review_reason=ambiguous_action` + `can_review`. |
| c2r | Ảnh LaPa: kính râm, có người thứ hai bị cắt ở mép phải | Chỉ gán mặt tài xế theo tâm trong README gói nhóm. Mắt và lông mày `occluded` + `sunglasses`, vị trí ước lượng từ tâm tròng kính, gọng và đối xứng hai bên (§4.3). 4 cờ `VISIBILITY_MIN` được Quân xem chéo độc lập: `false_positive`. |

### 2.1 Chi tiết ca khó clip g01-c3 (Loan, T25)

1. **Nhắm mắt 15 frame, sát ngưỡng 16 (frame 14–32).** Frame 15–29 là `closed` (15 frame); frame 14 và 30–32 là
   `half` (còn thấy mống mắt, mí che khoảng nửa). §4.2 cần `eyes_closed` > 0,5 s, tức ≥ 16 frame ở 30 fps, nên
   `eyes_closed_event=false` dù state vẫn `closed`. Chỉ cần coi frame 14 hoặc 30 là `closed` thì kết quả đảo thành
   `true`: ranh giới half/closed là phán đoán của người gán, cần reviewer xem lại biên.
2. **Ngáp đúng ngưỡng 30 frame (282–311).** Miệng há liên tục 282–311, n = 30 ≥ 30, nên `yawn_event=true` tại 282 và
   `false` tại 312 (end+1); `events.csv` ghi yawn 282–311, `confirmed`. Chọn `yawn` thay vì `other_open` dựa trên hình
   dạng miệng, là phán đoán thị giác; theo §4.1 yawn phải xét diễn biến cả đoạn (há dần, giữ, khép), nhưng đoạn này
   không có flag nên không qua review riêng; thời lượng đủ ngưỡng và trạng thái `confirmed` của công cụ không tự chứng
   minh đây là ngáp (hạn chế, xem §6).
3. **Landmark occluded và outside.** Ảnh f00170: tay che mắt trái (theo ảnh) nhưng viền kính và mắt phải còn thấy, nên
   8 điểm `mattrai` đặt `occluded` + `hand` (vị trí vẫn suy ra được). Vùng khuất hẳn như kính râm (f00217) hoặc khẩu
   trang (f00095) dùng `outside` + `sunglasses` / `mask`. Cờ `VISIBILITY_MIN` ở f00170 được reviewer An quyết định `false_positive`.
4. **Lỗi quy trình.** Theo Loan, lượt export đầu có 2 track tài xế (`MULTIPLE_DRIVER`) và ZIP landmark sai định dạng,
   đã sửa. ZIP export cấp **Job** không có tên task nên `normalize` báo `BAD_FRAME_MAP` (fail-closed); ZIP cấp **Task**
   (task 22, 23) thì không.
5. **Kết quả tự kiểm cuối (before, chưa cross-review).** 480 frame, 4 mặt, 200 landmark; 0 blocker, 0 error, 1 review:
   `VISIBILITY_MIN` ở `mattrai` f00170 (0 điểm visible < 4 theo §4.3), chờ reviewer quyết định.

*AI:* annotation c3 do Loan gán thủ công; Claude Code chỉ dùng để rà soát QC và giải thích guideline, không ghi lên CVAT.

## 3. Lỗi quy trình phát hiện khi tự kiểm

- **Chưa gộp group landmark (c1, lượt before):** 4 ảnh có 7 skeleton `group 0` → `check` báo 4 `BAD_GROUP` và bỏ qua
  các kiểm landmark khác của các ảnh đó. Đã gộp group trên CVAT; **ghi nhận ngoại lệ trình tự**: việc gộp làm trước
  khi lập review log, bản before vẫn là lần gán đầu nguyên trạng.
- **Event để `unknown` mặc định (c1):** các đoạn quan sát được nhưng event chưa đặt → `EVENT_UNKNOWN` /
  `UNKNOWN_NO_REASON`. Bài học: mặc định `unknown` không có nghĩa `false`, phải đặt giá trị rõ từ frame 0.
- **Export từ trang job thay vì trang task (c3):** `annotations.xml` chỉ có `<meta><job>`, không có tên task →
  `normalize` báo `BLOCKER BAD_FRAME_MAP` cho ZIP state. Sửa bằng cách export lại từ trang Task, không cần sửa nhãn.
- **Thông tin cá nhân trong export:** CVAT ghi email trong `<owner>`; mọi ZIP đưa vào bài được làm sạch trước khi
  chuẩn hóa (so khớp toàn bộ cây XML trước/sau để chắc không đổi nhãn).

## 4. Số liệu trước / sau

Lượt tự kiểm (chỉ clip của từng người, chưa gộp):

| Clip | before | after |
|---|---|---|
| c1 | 16 flag (blocker 0, error 6, review 10) | **2 flag (blocker 0, error 0, review 2)**: 16/16 flag before đã hết. 2 cờ mới đều là hệ quả có chủ đích của việc sửa, An review là `false_positive`: `EVENT_DURATION` 468–479 (event `pending` do chạm biên) và `VISIBILITY_MIN` `longmayphai` ảnh LaPa (lộ ra sau khi hết `BAD_GROUP`; giữ `occluded` + `pose`). Bản after cuối là export 20:20 (sau phân xử T24, xem §5); các lượt trước chỉ là bản tạm. |
| c2 | 4 flag (blocker 0, error 0, review 4): 4 `VISIBILITY_MIN` trên ảnh LaPa c2r, Quân xem chéo là `false_positive` | 4 flag, giống before: không có lỗi xác nhận nên không sửa nhãn. Before và after dùng **cùng một snapshot XML** (`dumped` 07:27 UTC, task `updated` 07:20 UTC), không export lại sau review; nhóm quyết định giữ nguyên nhãn vì review không xác nhận lỗi nào. |
| c3 | ZIP export từ job: 1 blocker `BAD_FRAME_MAP`. Export lại từ Task (bản dùng chính thức): 1 flag (blocker 0, error 0, review 1 — `VISIBILITY_MIN`) | 1 flag, giống before (An: `false_positive`); không sửa nhãn. Before và after dùng cùng một lần export (`dumped` 07:08 UTC). |

Bảng gộp cả nhóm (3 clip, 1 440 frame, 1 432 frame có track, 600 điểm landmark). Flag tự động:
before **21** (blocker 0, error 6, review 15) → after **7** (blocker 0, error 0, review 7: 6 `VISIBILITY_MIN` + 1
`EVENT_DURATION`, đều có quyết định `false_positive` trong `qc/review_log.csv`). Lỗi xác nhận theo tầng (`qc/qc_input_*.yaml`
do Quân điền sau phân xử; `qc/qc_summary.json` chạy lại từ bài nộp, khớp bản của Quân):

| Tầng | Mẫu số | Lỗi xác nhận before | Tỉ lệ before | Lỗi xác nhận after | Tỉ lệ after |
|---|---:|---:|---:|---:|---:|
| State frames | 1 432 | 50 (c1 148–189: 42; c1 140–147 từ phân xử T24: 8) | 3,5 % | 0 | 0 % |
| Landmark points | 600 | 200 (4 ảnh `BAD_GROUP` × 50 điểm) | 33,3 % | 0 | 0 % |
| Events (3 clip × 3 loại) | 9 | 4 (nguyên nhân gộp, sau khi bỏ flag trùng) | 44,4 % (theo cặp: 3/9 = 33,3 %) | 0 | 0 % |

**Quyết định QC hiện tại:** before **Rework (batch)** → after **Hold**. Lượt 20:30 từng cho Release khi chỉ xét quyết định trên flag và phân xử overlap. Phiếu mới nhận còn 18 dòng c2/c2r trống nên `review_complete=false`; số đếm lỗi giữ nguyên. Chưa đủ căn cứ chốt review toàn bộ checklist.

**Cách đếm:**
- Event: tử số 4 là số *nguyên nhân* lỗi (c1: `eyes_closed` để `unknown`, `eyes_closed` 468 để `false`, `yawn` để
  `unknown`, `phone` để `unknown`), còn mẫu số 9 là số cặp clip × loại event. Hai đơn vị không cùng loại; nếu đếm mỗi cặp
  clip–loại sai một lần thì tỉ lệ before là 3/9 = 33,3 %. Cả hai cách đều > 10 %, kết luận không đổi.
- `eyes_closed_event` 140–143 để `unknown` (sửa thành `false` ở lượt 20:20) không được cộng riêng vào tầng event, vì nằm
  trong nguyên nhân "`eyes_closed` để `unknown`" đã đếm.
- c2 376–399 `gaze=other` được giữ sau khi xem lại (§7), không tính là lỗi.

## 5. Đồng thuận và phân xử

`qc/agreement.json`: c1 (Khánh, `work/after`) so với c1-r2 (Quân, bản gán độc lập), `compare --intersect`. Tham chiếu
là một người gán khác, không phải gold, nên đây là **độ đồng thuận**, không phải độ chính xác.

Lượt cuối (c1 after 20:20 so với c1-r2 đã sửa, 20:30):

- **State:** 0/480 frame lệch. Mọi trường đồng thuận 100 % trên các frame đủ điều kiện so sánh (`eye` loại 8 frame
  tham chiếu `unknown` do asymmetric ở cả hai bên; `eyes_closed_event` nay so đủ 480/480 frame).
- **Event:** 2 event `eyes_closed` (18–33, 278–293) khớp tuyệt đối biên, F1 = 1,0; event `pending` 468–479 bị loại
  khỏi so sánh đúng quy tắc.
- **Landmark (3 ảnh tổng hợp, 150 điểm):** 150/150 điểm trong dung sai 5 px, `coord_errors` = 0, NME 0,0071.

Trước phân xử (lượt đầu): 8/480 frame state lệch (`eye_right` 140–147, agreement 98,3 %, κ = 0,945), 4 frame
`eyes_closed_event` bị loại vì tham chiếu `unknown`, 3/150 điểm lệch 5,1–5,4 px (NME 0,0074).

Phân xử (An, T24; người phân xử không gán c1). An không mở được CVAT c1 nên dựa vào video, ảnh anchor của gói nhóm và
toạ độ hai bên; không bên nào mặc định đúng:

| Ca | c1 (Khánh) | c1-r2 (Quân) | Quyết định | Căn cứ |
|---|---|---|---|---|
| `eye_right` 140–147 | `half` | `open` | **`open`** → Khánh sửa | Mắt phải mở như frame 139 và 148; phần sót của lỗi 148–189 |
| f00024 điểm 34 (`moingoai` 4/6) | x = 334,8 | x = 329,6 | **c1-r2 đúng** → Khánh dời ≈ 5 px | Chia đều viền trên giữa hai góc môi: x ≈ 330,4 |
| f00143 điểm 26 (góc ngoài mắt phải) | 380,7 | 375,3 | **c1 đúng** → Quân sửa | Điểm c1 nằm trên đỉnh góc mắt |
| f00292 điểm 8 (`longmayphai` ¾) | 374,6 | 379,7 | **c1 đúng** → Quân sửa | Chia đều đầu–cuối lông mày: x ≈ 375,6 |

Trạng thái sửa: **c1 (Khánh)** sửa trên CVAT và export lại 20:05 và 20:20 — `eye_right` 140–147 `half` → `open`; điểm 34
f00024 dời từ (334,8; 310,6) về (333,2; 310,4), cách điểm c1-r2 3,8 px; và theo câu hỏi của data engineer, sửa thêm
`eyes_closed_event` 140–143 `unknown` → `false` (sót khi gán: cùng đoạn asymmetric, keyframe 144–145 đã là `false`; hai
mắt đều thấy rõ, mắt phải mở, nên không phải trường hợp mất bằng chứng; An xác nhận). Mỗi lượt đã đối chiếu: chỉ đúng các
frame/điểm trên thay đổi. **c1-r2 (Quân)** sửa điểm 26 (f00143) và điểm 8 (f00292), export lại `exports/overlap`.

## 6. Hạn chế

- Clip tổng hợp ngắn (16 s) và mặt gần như đứng yên: không đại diện cho chuyển động, ánh sáng, camera thật trong xe.
- Mỗi clip chỉ một annotator chính; đo đồng thuận chỉ có trên c1 và 3 ảnh tổng hợp, mẫu nhỏ.
- Ngưỡng event tính theo frame ở 30 fps; đoạn sát ngưỡng (15/16, 29/30 frame) rất nhạy với một frame biên, cần
  reviewer xem lại biên thay vì chỉnh để đủ ngưỡng.
- Ảnh LaPa: trạng thái điểm không được so với gold và điểm `outside` bị tính sai vị trí, nên quy tắc chấm có thể phạt
  các điểm `outside` được đánh dấu đúng guideline (mặt nghiêng). Nhóm vẫn chọn trạng thái theo bằng chứng, không theo điểm.
- Bước gộp group c1 làm trước review log (ngoại lệ trình tự, đã ghi nhận ở mục 3).
- Phiếu bổ sung đã có review riêng c3, gồm ngáp 282–311; checklist c2/c2r chưa hoàn tất.
- Một số mốc frame khi review (c1: 16, 29, 12 frame) được An tìm bằng cách đo độ sáng vùng mắt/miệng trên video của gói
  nhóm, rồi xem lại bằng mắt ở frame biên. Phép đo chỉ dùng để định vị chỗ cần xem, không tạo nhãn; ca sát ngưỡng
  (29 so với 30) vẫn nên có người thứ hai đếm lại.
- Các cờ `false_positive` trên ảnh LaPa dựa vào phán đoán rằng vị trí ước lượng đủ căn cứ; nhóm không tra nhãn gốc
  LaPa để kiểm, nên `false_positive` ở đây không có nghĩa là vị trí đã được xác minh đạt ngưỡng gold.
- Ghi chú gán ban đầu của c2r có nhắc tới cách chấm LaPa (điểm `outside` bị tính sai vị trí) như một lý do không đặt
  `outside`. Cách chấm không phải căn cứ hợp lệ: quyết định giữ `occluded` chỉ đứng được nhờ bằng chứng thị giác (tâm
  tròng kính, gọng, đối xứng hai bên), và đó là điều Quân xác nhận khi xem chéo. Vế viện dẫn cách chấm đã được bỏ khỏi
  cột `decision` của 4 dòng c2r trong `review_log.csv` (lead sửa câu chữ, không đổi `status`).
- Cột `annotation_version` trong `qc/review_log.csv` ghi hash ZIP tại lúc reviewer xem (bản của data engineer); ZIP nộp
  đã làm sạch nên hash khác. Nội dung nhãn đã được đối chiếu: normalize từ `submission/exports/after` khớp từng dòng với
  bản gộp của data engineer, và cùng 7 `issue_id`.
- Đã chép nguyên bản phiếu An vào `qc/qc_form.csv`: 54 dòng, 34 pass, 2 n/a; 18 dòng c2/c2r chờ Quân (An gán c2 nên không tự QC). Đoạn c2 376–399 giữ `gaze=other` vẫn cần ghi nhận trong phiếu của Quân.
- A7 c1 còn ghi overlap chưa sửa pt26/pt8 và “không thuộc bài nộp”; ghi chú này đã cũ: overlap có trong bài nộp, bản cuối tái lập đạt 150/150 điểm trong dung sai. Giữ nguyên lời reviewer để truy vết; cần reviewer cập nhật ghi chú.
- A8 được An đánh pass nhưng evidence vẫn chờ xác nhận quyền. Manifest khớp `perm-synth-0001` / `lapa-licence-teaching`; `data/ATTRIBUTION.md` ghi phạm vi học tập phi thương mại cho LaPa. Đây là đối chiếu hồ sơ, chưa xác nhận độc lập tính hợp lệ permission_ref; cần người phụ trách xác nhận.
- An đã xem lại video c3 và overlay landmark. A7 c1r/c3/c3r là kiểm bằng mắt, chưa đo từng điểm ±5px. Modality c1/c3 là `synthetic_rgb`, c2 là `simulated_gray`, các ảnh LaPa là `rgb`.

## 7. Bonus B — Temporal checker (Loan)

**Trạng thái (2026-12-07):** code ở branch `loan/bonus-b-temporal`, PR #1 (commit `6ebded5`), **đã merge** vào
`main` (commit merge local, Khánh push). Toàn bộ nằm trong `submission/bonus/` (không sửa `dms_lab/`, `config/` hay test của đề).

- **Quy tắc** (chỉ đọc, mức `review`: yêu cầu xem lại, không phải lỗi đã xác nhận):
  - `X_STATE_FLICKER`: trên `eye`/`mouth`/`head`/`gaze`, một đoạn 1–2 frame mang giá trị B kẹp giữa cùng một giá
    trị A ở hai bên (A A B A A), thường do một keyframe lạc trên CVAT.
  - `X_EVENT_GAP_SPLIT`: cụm từ hai đoạn bằng chứng trở lên (cùng giá trị), các khoảng hở mỗi chỗ 1–3 frame; độ dài
    cả cụm tính cả khoảng hở đạt ngưỡng event (§4.2), nhưng ít nhất một mảnh chưa đạt ngưỡng và không chạm biên clip;
    event không được đặt `true` trên khoảng hở. Checker gốc không nhận diện quan hệ chia cắt giữa các mảnh nên có thể
    im lặng khi mọi mảnh đều dưới ngưỡng (bẫy 15/16 frame); nó vẫn có thể báo lỗi riêng trên một mảnh.
  - Ngoại lệ chung: chỉ xét giá trị quan sát được và xác định; không nối qua frame thiếu, track ẩn hay giá trị
    `unknown`/`occluded`. Frame ở khoảng hở đã có cờ `X_EVENT_GAP_SPLIT` thì không báo thêm `X_STATE_FLICKER`, nên
    khi lập ground truth không tính đó là bỏ sót.
- **Review code (Khánh):** PR chỉ thêm file trong `submission/bonus/` (kèm `submission/__init__.py`), không có ảnh,
  video hay dữ liệu; email commit là noreply. Chạy lại trên máy Khánh: test bonus 29 passed; cả bộ test 84 passed,
  1 skipped. Con số 113 Loan báo = 84 (bộ test chung, không gom `submission/bonus`) + 29 (test bonus); sau khi merge vào
  `main` (20:40) chạy lại: 29 passed và 84 passed, 1 skipped.
- **Đánh giá tổng hợp:** 21 ca do Loan tự dựng, P = R = 1,0. Con số này chỉ chứng minh checker bắt đúng các mẫu đã
  thiết kế, **không** phải độ chính xác thực tế.
- **Bộ stress (theo `bonus/README.md`):** 200 clip sinh ngẫu nhiên. Khi khoảng mở mắt lại ≥ 4 frame: TP 93, FP 0.
  Khi generator coi khoảng mở lại 1–3 frame giữa hai lần nhắm là hợp lệ: TP 90, FP 178, FN 0 (precision ≈ 0,34).
  Toàn bộ 178 FP cùng một nguyên nhân: hai lần chớp mắt sát nhau bị gộp thành một event. Đây là giả định tổng hợp,
  không phải precision thực tế, nhưng cho thấy hạn chế thật: checker dễ báo nhầm các chuyển trạng thái ngắn hợp lệ,
  nên mỗi cờ cần người xem hình quyết định.
- **Đánh giá trên dữ liệu gán nhãn của nhóm:** c1/c2/c3 là clip tổng hợp (checker chỉ đọc state theo frame,
  không dùng ảnh LaPa), nên đây vẫn chưa phải đánh giá trên video thật. Loan chạy checker trên `work/after` gộp của Quân
  (3 clip, 1 440 frame, 1 432 frame có track, 4 event), tham số mặc định (`MAX_FLICKER=2`, gap ≤ 3), không chỉnh sau
  khi xem dữ liệu: **0 flag** trên cả 3 clip. Vì vậy chưa có TP/FP; precision không xác định. 0 flag nghĩa là "checker
  không báo", không chứng minh nhãn không có lỗi thời gian, nên recall chỉ đo được khi reviewer độc lập tìm FN. Ground truth do người không viết
  checker lập bằng cách xem từng đoạn trên CVAT, ghi TP / FP và tìm FN:
  - c1 → Quân (Khánh là người gán c1 nên không tự review);
  - c2, c3 → Khánh.

  Kết quả rà độc lập (Khánh, c2/c3, xem frame từ video gói nhóm; **chỉ rà các vùng sát ngưỡng**, không rà đủ 480 frame):

  | Clip | Phạm vi đã rà | Trường | Flag checker | FN tìm được |
  |---|---|---|---:|---:|
  | c3 | 12–34 (nhắm mắt 15 frame, biên half/closed) | eye | 0 | 0 |
  | c2 | 329–342 (chớp mắt) | eye | 0 | 0 |
  | c2 | 262–300 (điện thoại 29 frame) | gaze | 0 | 0 |
  | c2 | 372–403 | gaze | 0 | 0 |

  Trên 4 vùng này: TP = FP = FN = 0, nên precision và recall đều **không xác định** (không có ca dương nào). Kết luận
  chỉ là: ở các vùng dễ phát sinh lỗi thời gian nhất, checker không báo nhầm và không bỏ sót. c1 (Quân) chưa có kết quả.
  Khi rà vùng 372–403 trên ảnh thu nhỏ, reviewer nghi 376–399 là nhìn thẳng (`road`). Người gán c2 xem lại ở độ phân
  giải đầy đủ: tròng đen dịch xuống trong đúng 24 frame rồi trở về ở frame 400, đầu vẫn `front`, không thấy vật bị nhìn.
  Reviewer xem lại và **giữ `gaze=other` + `ambiguous_action` + `can_review`**. Bài học: rà nhãn hướng nhìn phải xem ở
  độ phân giải gốc, ảnh thu nhỏ không đủ để thấy tròng đen.
