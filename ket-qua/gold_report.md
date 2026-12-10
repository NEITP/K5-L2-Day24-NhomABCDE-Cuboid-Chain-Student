# Báo cáo đối chiếu Gold ẩn (T8) · NhomABCDE

- **Bộ snapshot v1 đối chiếu:** `ket-qua/snapshots/r2_L{1..5}_K2.csv` (cùng bộ đã khóa cho QC 5)
- **Mốc commit v1:** `[TODO]`
- **Nguồn số liệu:** Ghi lại từ bảng kết quả Coach chiếu ở phút 200 (không chứa dữ liệu Gold thô).

## 1. Kết quả đối chiếu Gold theo lớp

| Lớp | Số hộp Gold | TP (BEV-IoU ≥ 0,50) | FP | FN | Precision | Recall | F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Car | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` |
| Truck | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` |
| Bus | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` |
| Cyclist | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` |
| Pedestrian | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` |
| **Tổng / F1 trọng số** | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` | **`[TODO]`** |

## 2. Chỉ số hình học & hướng đầu

| Chỉ số | Kết quả nhóm | Ngưỡng đạt tối đa (Rubric) | Ghi chú |
| --- | ---: | --- | --- |
| Số ca ngược đầu (lệch yaw > 90°) | `[TODO]` | `0` ca (4đ) | `[TODO]` |
| Sai số đáy trung bình (m) | `[TODO]` | `≤ 0,20 m` | `[TODO]` |
| Sai số kích thước trung bình (%) | `[TODO]` | `≤ 15%` | `[TODO]` |
| Số cặp ghép bị E7 (BEV-IoU ∈ [0,50; 0,70)) | `[TODO]` | Càng thấp càng tốt | `[TODO]` |

## 3. Phân tích chuyển tiếp giữa các lượt (`T → K1` và `K1 → K2`)

| Cặp lượt | Bắt thật (sai → đúng) | Gây thêm (đúng → sai) | Bỏ lọt (sai → sai) | Ghi chú |
| --- | ---: | ---: | ---: | --- |
| `T → K1` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` |
| `K1 → K2` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` |

## 4. Ba nhận xét có số liệu (bắt buộc theo T8)

1. **Lỗi còn sót sau v1:** `[TODO: nêu rõ mã lỗi, lớp, số lượng / tỷ lệ từ bảng Gold và nguyên nhân]`
2. **Thao tác kiểm gây thêm lỗi & cách phòng tránh:** `[TODO: dẫn số ca gây thêm từ bảng chuyển tiếp, nêu thao tác cụ thể của K1/K2 làm hỏng hộp đúng và biện pháp phòng tránh]`
3. **Đồng thuận sai từ pre-label (ai cũng giữ nguyên nhưng Gold cho thấy sai):** `[TODO: nêu cụ thể ít nhất 1 ca (frame, box_id, lớp, lỗi từ r0 đến r2_K2 không có dòng audit) và giải thích vì sao đồng thuận cao ≠ đúng]`
