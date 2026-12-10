# Báo cáo Script kiểm lỗi & Cổng QC · NhomABCDE

- **Phụ trách chính:** Trần Đình Quang Vinh (`Vinh`) · **Đồng tác giả luật:** Nguyễn Công Quý (`Quy`), Trần Phạm Hoàng Phong (`Phong`)
- **Script:** `ket-qua/checks.py`
- **Công cụ đo:** `scripts/script_eval.py` (đo trên snapshot trước khi sửa `_T.csv` & `_K1.csv`, không đo trên `_K2.csv`)

## 1. Danh sách luật trong `checks.py` (yêu cầu ≥ 6 luật)

| Luật | Nguồn | Mã lỗi gắn cờ | Tiêu chí / Ngưỡng đo | Căn cứ chọn luật (từ audit vòng 1 / guideline) |
| --- | --- | :---: | --- | --- |
| `R_DAY` | Starter | `E2` | `|bottom - ground_z| > 0,3 m` | Quy tắc đáy chạm mặt đường |
| `R_SIZE` | Starter | `E3` | Ngoài khoảng Bảng 4.3 ±15% (cập nhật theo Đơn A/B nếu có) | Quy tắc kích thước chuẩn VF |
| `R_PTS` | Starter | `E6` | Số điểm LiDAR trong hộp `< 5` | Hộp thưa điểm / nghi hộp ma |
| `R_[TODO_1]` | Nhóm viết | `[TODO]` | `[TODO]` | `[TODO]` |
| `R_[TODO_2]` | Nhóm viết | `[TODO]` | `[TODO]` | `[TODO]` |
| `R_[TODO_3]` | Nhóm viết | `[TODO]` | `[TODO]` | `[TODO]` |

## 2. Kết quả đo Vòng 1 (`script_eval_r1.json`)

- **Snapshot đã chạy:** 10 file (`r1_L{1..5}_T.csv`, `r1_L{1..5}_K1.csv`)
- **Tổng quan:** Khớp = `[TODO]` · Audit so được = `[TODO]` · Audit ngoài mẫu (E5/không có ID) = `[TODO]` · Cờ duy nhất = `[TODO]`
- **Recall tổng:** `[TODO: tử/mẫu = giá trị hoặc null]`
- **Precision tối thiểu tổng:** `[TODO: tử/mẫu = giá trị hoặc null]` *(lưu ý: đây là cận dưới vì cờ không có trong audit có thể là lỗi người kiểm bỏ sót)*

### 2.1 Theo mã lỗi (Vòng 1)

| Mã lỗi | Audit so được | Số cờ | Khớp | Recall (`tử/mẫu`) | Precision tối thiểu (`tử/mẫu`) | Ghi chú (giải thích nếu `null`) |
| :---: | ---: | ---: | ---: | --- | --- | --- |
| `E1` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` |
| `E2` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` |
| `E3` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` |
| `E6` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` |
| `E7` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` |

### 2.2 Theo từng luật (Vòng 1)

| Luật | Số cờ | Khớp audit | Precision tối thiểu (`tử/mẫu`) | Nhận xét (tốt / hay cờ nhầm vì sao) |
| --- | ---: | ---: | --- | --- |
| `R_DAY` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` |
| `R_SIZE` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` |
| `R_PTS` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` |
| `R_[TODO_1]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` |
| `R_[TODO_2]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` |
| `R_[TODO_3]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` |

## 3. Minh họa cờ đúng, cờ nhầm & ca tự tạo (nếu thiếu ca thật)

### Cờ đúng (tối đa 3 ví dụ từ dữ liệu thật)
1. `[TODO: snapshot, frame, box_id, lớp, luật gắn cờ, kết quả đối chiếu audit/bev_viz]`
2. `[TODO]`
3. `[TODO]`

### Cờ nhầm (tối đa 2 ví dụ đã soi lại bằng `bev_viz.py`)
1. `[TODO: snapshot, frame, box_id, lớp, luật cờ nhầm, giải thích nguyên nhân sau khi mở bev_viz]`
2. `[TODO]`

### Minh họa luật mới (ghi riêng ngoài số đo nếu thiếu ca thật)
- `[TODO: ghi rõ ca thật hoặc ca tự tạo kiểm thử cho từng luật mới để chứng minh luật hoạt động đúng]`

## 4. Cập nhật theo Đơn đổi yêu cầu & Vận hành Cổng QC Vòng 2 (`script_eval_r2.json`)

- **Thay đổi trong `checks.py` cho vòng 2:** `[TODO: mô tả ngưỡng/luật chỉnh theo Đơn A hoặc Đơn B và các CR đã duyệt]`
- **Tổng số cờ trước cổng QC vòng 2:** `[TODO]` · **Đã sửa:** `[TODO]` · **Giữ lại có lý do:** `[TODO]` (nêu rõ frame, box_id, lý do).
- **Recall tổng vòng 2:** `[TODO: tử/mẫu]` · **Precision tối thiểu vòng 2:** `[TODO: tử/mẫu]`.
- **Kết luận về luật bắt tốt nhất & hạn chế của script:** `[TODO: mọi kết luận đều kèm số liệu]`
