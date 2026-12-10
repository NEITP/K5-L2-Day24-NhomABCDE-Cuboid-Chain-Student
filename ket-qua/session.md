# Hồ sơ phiên làm việc · Day 24

- **Mã nhóm:** NhomABCDE
- **Lớp:** K5-L2
- **Ngày thực hành:** `[TODO: YYYY-MM-DD]`
- **SEED (Coach cấp):** `[TODO]`
- **SHA256 danh sách frame (`session.py` in ra):** `[TODO]`
- **Cấu hình PointPillars chung (`best_config.json`):** `[TODO: mặc định / tên cấu hình & lý do chọn]`
- **Đơn đổi yêu cầu từ Coach (16:25):** `[TODO: Đơn A / Đơn B]`

## 1. Bảng phần việc & Task ID CVAT (Vòng 1)

| Phần việc | 6 mã frame | Tác giả (`T`) | `K1` (vòng 1) | `K2` (vòng 1) | CVAT Task ID | Số hộp `r0` |
| --- | --- | --- | --- | --- | --- | ---: |
| L1 | `[TODO]` | Tien | Vinh | Quy | `[TODO]` | `[TODO]` |
| L2 | `[TODO]` | Vinh | Quy | Phong | `[TODO]` | `[TODO]` |
| L3 | `[TODO]` | Quy | Phong | Khoa | `[TODO]` | `[TODO]` |
| L4 | `[TODO]` | Phong | Khoa | Tien | `[TODO]` | `[TODO]` |
| L5 | `[TODO]` | Khoa | Tien | Vinh | `[TODO]` | `[TODO]` |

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
