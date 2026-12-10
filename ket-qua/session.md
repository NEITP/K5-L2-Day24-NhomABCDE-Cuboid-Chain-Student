# Hồ sơ phiên làm việc · Day 24

- **Mã nhóm:** NhomABCDE
- **Lớp:** K5-L2
- **Ngày thực hành:** `2026-12-10`
- **Nguồn dữ liệu:** `Data-VF.zip` (`sequence_01`–`sequence_05`, 60 frame LiDAR + 7 camera `cam01/03/05/06/07/08/09` mỗi sequence)
- **Quy tắc chọn frame / SEED:** Chọn đều 6 frame cách nhau 10 bước (`f05, f15, f25, f35, f45, f55`) cho từng sequence `01..05` *(nếu Coach cấp `frames.txt` + SEED riêng đầu buổi, thay `local/frames.txt` và chạy lại `session.py`)*
- **SHA256 danh sách frame (`session.py`):** `8ded3676e855b847001545205b205eb5ab9c10e0bdc6a369200ee16f19e12e29`
- **Cấu hình PointPillars chung (`best_config.json`):** `d14_2A202603028/best_config.json` (`score_thr=0.5`, `range_m=50.0`, `passes=4`, `size_pad_m=0.1`, `truck_l_min=5.6`, `bus_l_min=9.0`, `min_points=0`)
- **Đơn đổi yêu cầu từ Coach (16:25):** `[TODO: Đơn A / Đơn B]`

## 1. Bảng phần việc & Task ID CVAT (Vòng 1 · `schedule.csv`)

| Phần việc | Sequence | 6 mã frame | Tác giả (`T`) | `K1` (vòng 1) | `K2` (vòng 1) | CVAT Task ID | Số hộp `r0` |
| --- | --- | --- | --- | --- | --- | --- | ---: |
| L1 | `sequence_01` | `s01f05 s01f15 s01f25 s01f35 s01f45 s01f55` | Tien | Vinh | Quy | `70` (`D14-DAY24-NHOMABCDE-L1-A`) | `85` (`Car:63, Cyc:20, Ped:2`) |
| L2 | `sequence_02` | `s02f05 s02f15 s02f25 s02f35 s02f45 s02f55` | Vinh | Quy | Phong | `[TODO]` | `[TODO]` |
| L3 | `sequence_03` | `s03f05 s03f15 s03f25 s03f35 s03f45 s03f55` | Quy | Phong | Khoa | `[TODO]` | `[TODO]` |
| L4 | `sequence_04` | `s04f05 s04f15 s04f25 s04f35 s04f45 s04f55` | Phong | Khoa | Tien | `[TODO]` | `[TODO]` |
| L5 | `sequence_05` | `s05f05 s05f15 s05f25 s05f35 s05f45 s05f55` | Khoa | Tien | Vinh | `[TODO]` | `[TODO]` |

## 2. Cập nhật lịch chuyền Vòng 2 (`schedule_r2.csv`)

- Thời điểm chốt lịch vòng 2: `[TODO]`
- Quy tắc đổi lượt: giữ nguyên tác giả `T` và 6 frame mỗi phần việc, hoán đổi `K1 ↔ K2`.
- Đề xuất đổi quy tắc áp dụng ở vòng 2 (chỉ các mã `da_duyet` trong `cr_form.csv`): `[TODO]`

| Phần việc | Tác giả (`T`) | `K1` (vòng 2) | `K2` (vòng 2) |
| --- | --- | --- | --- |
| L1 | Tien | Quy | Vinh |
| L2 | Vinh | Phong | Quy |
| L3 | Quy | Khoa | Phong |
| L4 | Phong | Tien | Khoa |
| L5 | Khoa | Vinh | Tien |

## 3. Khóa phiên bản v1 trước QC 5 & Gold

- Mốc commit khóa bộ `ket-qua/snapshots/r2_L{1..5}_K2.csv`: `[TODO: git commit hash]`
- Thời điểm khóa: `[TODO]`
- Kết quả tự kiểm `labkit`:
  - `--checkpoint round-1`: `[TODO: Đạt / thời gian]`
  - `--checkpoint qc`: `[TODO: Đạt / thời gian]`
  - `--checkpoint submit`: `[TODO: Đạt / thời gian]`
