# Hồ sơ phiên làm việc · Day 24

- **Mã nhóm:** NhomABCDE
- **Lớp:** K5-L2
- **Ngày thực hành:** `2026-12-10` (hoàn tất tổng hợp, đồng bộ kiểm chứng trên `main`: `2026-12-11`)
- **Nguồn dữ liệu:** `Data-VF.zip` (`sequence_01`–`sequence_05`, 60 frame LiDAR + 7 camera `cam01/03/05/06/07/08/09` mỗi sequence)
- **Quy tắc chọn frame / SEED:** Chọn đều 6 frame cách nhau 10 bước (`f05, f15, f25, f35, f45, f55`) cho từng sequence `01..05` (30 frame không trùng, mỗi phần việc 1 sequence riêng).
- **SHA256 danh sách frame (`session.py`):** `8ded3676e855b847001545205b205eb5ab9c10e0bdc6a369200ee16f19e12e29`
- **Cấu hình PointPillars chung (`best_config.json`):** `d14_2A202603028/best_config.json` (`score_thr=0.5`, `range_m=50.0`, `passes=4`, `size_pad_m=0.1`, `truck_l_min=5.6`, `bus_l_min=9.0`, `min_points=0`)
- **Đơn đổi yêu cầu từ Coach (16:25):** **Đơn A** (`ĐX-04` trong `cr_form.csv`): thu hẹp phạm vi ngang về `√(x² + y²) ≤ 30,0 m`, siết dung sai kích thước Bảng 4.3 VF còn **±5%** (`Car`, `Truck`, `Bus`) và **±10%** (`Pedestrian`, `Cyclist`).

## 1. Bảng phần việc & số lượng cuboid Vòng 1 (`schedule.csv`)

| Phần việc | Sequence | 6 mã frame | Tác giả (`T`) | `K1` (r1) | `K2` (r1) | CVAT Task ID | `r0` | `r1_T` | `r1_K1` | `r1_K2` (v0) |
| --- | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| L1 | `sequence_01` | `s01f05 s01f15 s01f25 s01f35 s01f45 s01f55` | Tien | Vinh | Quy | `#70` (máy Tien) | 85 | 57 | 57 | 57 |
| L2 | `sequence_02` | `s02f05 s02f15 s02f25 s02f35 s02f45 s02f55` | Vinh | Quy | Phong | `#39` (máy Vinh) | 82 | 60 | 60 | 60 |
| L3 | `sequence_03` | `s03f05 s03f15 s03f25 s03f35 s03f45 s03f55` | Quy | Phong | Khoa | CVAT local Quy | 72 | 63 | 62 | 62 |
| L4 | `sequence_04` | `s04f05 s04f15 s04f25 s04f35 s04f45 s04f55` | Phong | Khoa | Tien | CVAT local Phong | 77 | 81 | 79 | 73 |
| L5 | `sequence_05` | `s05f05 s05f15 s05f25 s05f35 s05f45 s05f55` | Khoa | Tien | Vinh | CVAT local Khoa | 85 | 96 | 96 | 96 |
| **Tổng** | **5 seq** | **30 frame** | — | — | — | — | **401** | **357** | **354** | **348** |

## 2. Lịch chuyền & số lượng cuboid Vòng 2 (`schedule_r2.csv`, Đơn A `≤ 30,0 m`)

- **Quy tắc đổi lượt:** Giữ nguyên tác giả `T` và 6 frame mỗi phần việc, hoán đổi `K1 ↔ K2` (`scripts/session.py --round 2`).
- **Đề xuất áp dụng (`da_duyet` trong `cr_form.csv`):** `ĐX-01` (hộp ma mặt đường `rule_ground_ghost`), `ĐX-02` (siết đáy `≤ 0,20 m` qua góc Side + cổng QC), `ĐX-04` (**Đơn A**: `≤ 30,0 m`, `±5%` / `±10%`).
- **Đề xuất chờ duyệt (`cho_duyet` — KHÔNG áp dụng ở vòng 2):** `ĐX-03` (`[R-ABCDE-05]`, ca người dừng xe 2 bánh chống chân) → đánh dấu `ambiguous_pending=yes` trong `qc5.csv` (2 ca tại L3).

| Phần việc | Tác giả (`T`) | `K1` (r2) | `K2` (r2) | `r2_T` | `r2_K1` | `r2_K2` (bản v1) | Trạng thái bàn giao |
| --- | --- | --- | --- | ---: | ---: | ---: | --- |
| L1 | Tien | Quy | Vinh | 42 | 42 | **42** | Đủ 7/7 snapshot |
| L2 | Vinh | Phong | Quy | 39 | 39 | **39** | [7/7 tệp, K1 và K2 ngoại tuyến chờ xác nhận](snapshots/README.md) |
| L3 | Quy | Khoa | Phong | 49 | 49 | **49** | Đủ 7/7 snapshot |
| L4 | Phong | Tien | Khoa | 42 | 42 | **42** | Đủ 7/7 snapshot |
| L5 | Khoa | Vinh | Tien | 46 | 46 | **46** | Đủ 7/7 snapshot |
| **Tổng** | — | — | — | **218** | **218** | **218** | **35/35 tệp**, gồm 2 bản L2 chờ xác nhận CVAT |

## 3. Khóa phiên bản v1, Nghiệm thu QC 5 & Tự kiểm `labkit` trên `main`

- **Lịch sử hợp nhất trên `main`:** Đã merge đủ 5 nhánh thành viên cùng PR `#1` (`feat/audit-phong`), PR `#2` (`feat/qa-khoa`), PR `#3` (`feat/script-vinh`, mốc `b43a7fc`), sau đó đồng bộ hoàn chỉnh `audit_log_r1/r2.csv` (`58` & `13` dòng), `audit_report_r1/r2.json`, `script_eval_r1/r2.json`, `member_report_v0/v1.md`, `qc5.csv`/`qc5-frames.csv`/`decision.md`/`qc5.pdf`, `gold_report.md` và `present.pdf`.
- **Tổng hợp nghiệm thu QC 5 (`ket-qua/decision.md` & `ket-qua/qc5.pdf`):**
  - Mẫu cuboid `qc5.csv`: **64 hộp** (`≥ 60`, `minPart = 12`, `traps = 15`, `Truck/Bus = 8`), `0` lỗi nặng, `3/64 = 4,69%` lỗi chính (CI Wilson 95%: `1,6–12,9%`), `5` lỗi nhẹ `E8` (`L1: 2`, `L4: 3`), `2` ca chờ phân xử `ĐX-03`.
  - Quét frame `qc5-frames.csv`: **6/6 frame** (`≥ 1` frame/phần việc), **`0/6` frame có E5** (`0` E5 nặng).
  - **Quyết định chính thức:** **`Hold`** — Phong và Quý cần đối chiếu xác nhận `r2_L2_K1/K2` trên CVAT Task `#39`, QA kiểm lại mẫu khóa `L2` và Coach phân xử `2` ca `ĐX-03`.
- **Chi phí sửa pre-label & hiệu suất toàn nhóm:** `Kept=128`, `Edited=51`, `Deleted=222`, `Added=39` → `chi_phi_sua = 131,1` (tiết kiệm **39,9%**); hiệu suất **`153,88` cuboid/giờ** (`218` hộp / `85` phút).
- **Kết quả tự kiểm trên nhánh `main`:**
  - `python -m labkit --checkpoint round-1`: **PASS (`rc=0`)**
  - `python -m labkit --checkpoint qc`: **PASS (`rc=0`)**
  - `python -m labkit --checkpoint submit`: **PASS (`rc=0`)**
  - `python -m unittest discover tests`: **PASS `22/22` test (`rc=0`)**
