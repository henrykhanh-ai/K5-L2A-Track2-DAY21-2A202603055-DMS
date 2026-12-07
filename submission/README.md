# Day 21 · DMS — Nhóm g01 (K5-L2A)

> **Cập nhật 2026-12-07 23:45.** Đủ 6 ZIP before, 6 ZIP after, 2 ZIP overlap. Phiếu QC đủ 54/54 dòng (pass hoặc n/a). QC: before Rework (batch) → after Release.

Repo nộp: `henrykhanh-ai/K5-L2A-Track2-DAY21-NguyenDuyKhanh-2A202603055-DMS`, tag `day21-submission`.

## Phiên bản

| Thành phần | Phiên bản |
|---|---|
| CVAT | Community **v2.74.1** (Docker Desktop + WSL Ubuntu, chạy local) |
| Toolkit | `dms_lab` **1.1.0** (`pyproject.toml`) |
| Guideline | **dms-lab-v1.1** (`config/taxonomy.v1.1.yaml`) |
| Python | 3.12.8 (yêu cầu ≥ 3.10); chạy với `PYTHONUTF8=1` trên Windows |
| Gói đề | `day21-g01-package.zip`, clip `g01-c1`, `g01-c2`, `g01-c3` và ảnh thật `g01-c1r`, `g01-c2r`, `g01-c3r` |

## Lệnh chạy lại

Chạy từ gốc repo, PowerShell, sau khi giải nén gói nhóm vào `data/` và tạo `.venv`.

```powershell
$env:PYTHONUTF8 = '1'
python -m pip install -r requirements.txt
python -m dms_lab preflight --cvat off
python -m pytest -q
```

Mỗi annotator tạo task trên CVAT local của mình với tên đúng mẫu `day21-g01-state-<clip>` /
`day21-g01-landmark-<clip>` (bản gán độc lập thêm `-r2`), nhãn lấy nguyên từ `config/cvat_state_labels.json` và
`config/cvat_skeleton_labels.json`. Export bằng giao diện CVAT từ **trang Task** (Export task dataset), định dạng
`CVAT for video 1.1` (state) và `CVAT for images 1.1` (landmark), tắt *Save images*, tên ZIP là tên task.

**Bước nội bộ đã làm trước khi nộp (không cần chạy lại):** mỗi ZIP export được làm sạch bằng script riêng của
nhóm (`tools_local/clean_zip.py`, không commit): bỏ email và tên thật trong `<owner>`/`<assignee>`, so khớp toàn bộ
cây XML trước/sau để chắc nhãn không đổi. Ví dụ: `python tools_local/clean_zip.py --input exports/before --out
exports_clean/before --alias A`. **ZIP trong `submission/exports/` đã là bản sạch**; tái lập bắt đầu từ các ZIP này.

Tái lập từ bài nộp (gói nhóm giải nén vào `data/` để có `data/manifests/` — giống `submission/manifest/`):

```powershell
python -m dms_lab normalize --input submission/exports/before  --out work/before
python -m dms_lab check     --input work/before  --out reports/before
python -m dms_lab normalize --input submission/exports/after   --out work/after
python -m dms_lab check     --input work/after   --out reports/after
python -m dms_lab normalize --input submission/exports/overlap --out work/overlap
python -m dms_lab compare   --ref work/after --pred work/overlap --intersect --out qc/agreement.json
python -m dms_lab qc --input submission/qc/qc_input_after.yaml --before submission/qc/qc_input_before.yaml --out qc/qc_summary.json
# Use the completed source form: submission/qc/qc_form.csv; do not overwrite it with a template.
```

Đã chạy lại đúng các lệnh trên từ gốc repo (dữ liệu trong `submission/`) lúc 20:30 (`dms_lab` 1.1.0): before 21 flag, after 7 flag, `agreement.json`
và `qc_summary.json` khớp từng giá trị với bản của data engineer (chỉ khác đường dẫn `reference`/`prediction`).

Cập nhật sau khi đủ phiếu QC (23:45): 18 dòng c2/c2r do Quân (reviewer độc lập) điền, ghi chú A7 c1 cập nhật sau sửa T24; `review_complete=true`, chạy lại `qc`: after **Release**. Annotation không đổi nên normalized, check và agreement giữ nguyên. A8: xem hạn chế trong report.

## Thành viên và đóng góp

| Thành viên | Vai trò | Đóng góp |
|---|---|---|
| Khánh (A) | Lead, annotator c1 | Gán c1 (state + landmark), export và làm sạch ZIP c1, viết công cụ làm sạch ZIP, kiểm chéo export c3, review code Bonus B, được phân công rà độc lập Bonus B trên c2/c3 (chưa hoàn thành), gom bài, viết README và report. |
| An (B) | Annotator c2, reviewer | Gán c2, review flag và điền `qc/review_log.csv`, phân xử bất đồng, điền phiếu QC. |
| Loan (C) | Annotator c3, bonus | Gán c3 (state + landmark), export lại từ cấp Task, viết ca khó c3 (report §2.1), Bonus B Temporal (PR #1, commit `6ebded5`, đã merge; xem report §7). |
| Quân (D) | Annotator độc lập c1-r2, data engineer | Gán độc lập c1 (`-r2`), gom 6 ZIP before/after và 2 ZIP overlap, chạy normalize/check/compare, điền `qc_input_*.yaml`; được phân công rà độc lập Bonus B trên c1 (chưa hoàn thành). |

TODO: mỗi thành viên tự xác nhận dòng của mình trước khi nộp.

## Nội dung thư mục

| Thư mục / tệp | Nội dung |
|---|---|
| `manifest/` | `clips.csv`, `frame_map.csv` từ gói nhóm (giữ nguyên tên cột, mã clip) |
| `exports/before`, `exports/after` | mỗi thư mục 6 ZIP annotations-only đã làm sạch — đủ 6/6 mỗi thư mục. c2 và c3 không có lỗi xác nhận nên after là cùng lần export với before. c1 after là bản sau phân xử T24 (export 20:20) |
| `exports/overlap` | 2 ZIP `-c1-r2` (Quân, bản sau phân xử T24) |
| `normalized/` | đầu ra `normalize` từ `exports/after` (1 440 state, 600 điểm, 4 event) |
| `qc/before`, `qc/after` | `issues.csv`, `summary.json`, `report.html` (before 21 flag, after 7 flag) |
| `qc/review_log.csv` | log review chính thức của An (B): 23 dòng, c1/c1r/c2r/c3 |
| `qc/agreement.json`, `qc/qc_summary.json` | đồng thuận c1 vs c1-r2 (state 0 lệch, landmark 0 lỗi, event F1 1,0); QC before Rework (batch) → after Release |
| `qc/qc_form.csv` | phiếu QC 54/54 dòng: An điền c1/c1r/c3/c3r, Quân điền c2/c2r (An gán c2 nên không tự QC) |
| `qc/qc_input_before.yaml`, `qc/qc_input_after.yaml` | đầu vào lệnh `qc` (mẫu số và lỗi xác nhận theo tầng; Quân điền) |
| `report.md` | báo cáo ca khó, số liệu trước/sau, phân xử, hạn chế, Bonus B |
| `bonus/` | Bonus B Temporal (Loan, PR #1 đã merge): checker `X_STATE_FLICKER`, `X_EVENT_GAP_SPLIT`, test (29), đánh giá tổng hợp; `results/team_after/` = kết quả trên dữ liệu nhóm (0 flag) + rà độc lập c2/c3 |

Không có ảnh, video, `.env` hay gói đề trong repo (ảnh LaPa chỉ dùng cho giảng dạy, không phát lại).
