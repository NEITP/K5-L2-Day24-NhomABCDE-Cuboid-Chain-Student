# Hồ sơ phiên làm việc · Day 24

- **Mã nhóm:** NhomABCDE
- **Lớp:** K5-L2
- **Ngày thực hành:** `2026-12-10`
- **Nguồn dữ liệu:** `Data-VF.zip` (`sequence_01`–`sequence_05`, 60 frame LiDAR + 7 camera `cam01/03/05/06/07/08/09` mỗi sequence)
- **Quy tắc chọn frame / SEED:** Chọn đều 6 frame cách nhau 10 bước (`f05, f15, f25, f35, f45, f55`) cho từng sequence `01..05` (30 frame không trùng, mỗi phần việc 1 sequence riêng).
- **SHA256 danh sách frame (`session.py`):** `8ded3676e855b847001545205b205eb5ab9c10e0bdc6a369200ee16f19e12e29`
- **Cấu hình PointPillars chung (`best_config.json`):** `d14_2A202603028/best_config.json` (`score_thr=0.5`, `range_m=50.0`, `passes=4`, `size_pad_m=0.1`, `truck_l_min=5.6`, `bus_l_min=9.0`, `min_points=0`)
- **Đơn đổi yêu cầu từ Coach (16:25):** **Đơn A** (`ĐX-04` trong `cr_form.csv`): thu hẹp phạm vi ngang về `√(x² + y²) ≤ 30,0 m`, siết dung sai kích thước Bảng 4.3 VF còn **±5%** (`Car`, `Truck`, `Bus`) và **±10%** (`Pedestrian`, `Cyclist`).

## 1. Bảng phần việc & Task ID CVAT (Vòng 1 · `schedule.csv`)

| Phần việc | Sequence | 6 mã frame | Tác giả (`T`) | `K1` (vòng 1) | `K2` (vòng 1) | CVAT Task ID (local tác giả) | Số hộp `r0` | Số hộp `r1_T` |
| --- | --- | --- | --- | --- | --- | --- | ---: | ---: |
| L1 | `sequence_01` | `s01f05 s01f15 s01f25 s01f35 s01f45 s01f55` | Tien | Vinh | Quy | `#70` (`D14-DAY24-NHOMABCDE-L1-A`) | 85 | 57 |
| L2 | `sequence_02` | `s02f05 s02f15 s02f25 s02f35 s02f45 s02f55` | Vinh | Quy | Phong | `#39` (máy Vinh) | 82 | 60 |
| L3 | `sequence_03` | `s03f05 s03f15 s03f25 s03f35 s03f45 s03f55` | Quy | Phong | Khoa | CVAT local máy Quy | 72 | 63 |
| L4 | `sequence_04` | `s04f05 s04f15 s04f25 s04f35 s04f45 s04f55` | Phong | Khoa | Tien | CVAT local máy Phong | 77 | 81 |
| L5 | `sequence_05` | `s05f05 s05f15 s05f25 s05f35 s05f45 s05f55` | Khoa | Tien | Vinh | CVAT local máy Khoa | 85 | 96 |
| **Tổng** | **5 sequence** | **30 frame** | — | — | — | — | **401** | **357** |

## 2. Cập nhật lịch chuyền Vòng 2 (`schedule_r2.csv`)

- **Quy tắc đổi lượt:** Giữ nguyên tác giả `T` và 6 frame mỗi phần việc, hoán đổi `K1 ↔ K2` (`scripts/session.py --round 2`).
- **Đề xuất đổi quy tắc áp dụng ở vòng 2 (chỉ các mã `da_duyet` trong `ket-qua/cr_form.csv`):**
  - `ĐX-01` (`[R-ABCDE-06]`): Bổ sung ngưỡng định lượng xóa hộp ma mặt đường (`rule_ground_ghost`).
  - `ĐX-02` (`[R-ABCDE-01]`): Siết kiểm đáy qua góc Side + cổng QC `checks.py`, mục tiêu `|bottom - ground_z| ≤ 0,20 m`.
  - `ĐX-04` (`[R-ABCDE-03]`, Đơn A): Phạm vi ngang `≤ 30,0 m`, dung sai kích thước `±5%` (`Car/Truck/Bus`) và `±10%` (`Ped/Cyc`).
- **Đề xuất `cho_duyet` (KHÔNG áp dụng ở vòng 2):** `ĐX-03` (`[R-ABCDE-05]`, ca người dừng xe 2 bánh chống chân) → giữ nguyên quy tắc v0 và đánh dấu `ambiguous_pending=yes` nếu rơi vào mẫu QC 5.

| Phần việc | Tác giả (`T`) | `K1` (vòng 2) | `K2` (vòng 2) | Số hộp `r2_K2` (bản v1, `≤ 30 m`) |
| --- | --- | --- | --- | ---: |
| L1 | Tien | Quy | Vinh | `42` (đã chốt trên `feat/hoso-tien`) |
| L2 | Vinh | Phong | Quy | Chờ merge `feat/script-vinh` |
| L3 | Quy | Khoa | Phong | `49` (đã chốt trên `feat/guideline-quy`) |
| L4 | Phong | Tien | Khoa | Chờ merge `feat/audit-phong` |
| L5 | Khoa | Vinh | Tien | Chờ merge `feat/qa-khoa` |

## 3. Khóa phiên bản v1 & tự kiểm `labkit`

- **Phạm vi nhánh `feat/hoso-tien` (L1):** Đã hoàn tất đủ **7/7 snapshot L1** (`r0_L1.csv`, `r1_L1_{T,K1,K2}.csv`, `r2_L1_{T,K1,K2}.csv`), `schedule.csv`, `schedule_r2.csv`, `TEAM.md`, `session.md`, `gold_report.md` và `present.pdf` (5 slide).
- **Chất lượng `r2_L1_K2.csv` (42 hộp `≤ 30,0 m`):** 0 hộp ngoài `30,0 m`, 0 vi phạm kích thước Đơn A (`ĐX-04`), 0 lỗi cứng `R_DAY/R_SIZE/R_PTS/R_OVERLAP/R_GROUND_GHOST/R_YAW_ALIGN`, sai số đáy lớn nhất `max|bottom - ground_z| = 0,139 m ≤ 0,20 m` (`ĐX-02`), 6 hộp bật `occluded = 1`.
- **Kiểm tra cấu trúc `labkit` (tại nhánh `feat/hoso-tien`):** Toàn bộ tệp và 7/7 snapshot L1 đạt chuẩn cột & mã frame (`load_schedule` và `verify_csv` PASS); `python -m labkit --checkpoint submit` toàn nhóm sẽ chạy sau khi merge đủ 4 nhánh còn lại vào `main`.
