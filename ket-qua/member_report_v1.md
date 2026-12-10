# Báo cáo điểm yếu & Cải thiện v1 (Sau Vòng 2) · NhomABCDE

- **Nguồn:** `ket-qua/audit_log_r1.csv` (`[TODO]` dòng) và `ket-qua/audit_log_r2.csv` (`[TODO]` dòng, tổng hợp từ `scripts/audit_report.py`)
- **Phụ trách:** Trần Phạm Hoàng Phong (`Phong`)
- **Ghi chú bối cảnh so sánh:** Vòng 2 giữ nguyên tác giả `T` và 6 frame mỗi phần việc, hoán đổi vai `K1 ↔ K2`, áp dụng `guideline_v1.md` và cổng QC `checks.py`. `[TODO: nêu thêm thay đổi số hộp / Đơn A hoặc B nếu ảnh hưởng số đo]`

## Bảng 1 · Mã lỗi × Tác giả Vòng 2 (`nguon_loi = T`)

| Tác giả | Phần việc | Tổng hộp (`r2_T`) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng lỗi | Lỗi / 10 hộp |
| --- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Tien` | L1 | `[TODO]` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `[TODO]` |
| `Vinh` | L2 | `[TODO]` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `[TODO]` |
| `Quy` | L3 | `[TODO]` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `[TODO]` |
| `Phong` | L4 | `[TODO]` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `[TODO]` |
| `Khoa` | L5 | `[TODO]` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `[TODO]` |

## Bảng 2 · Lỗi bị bỏ lọt × Người kiểm K1 Vòng 2 & Lỗi gây thêm (`nguon_loi = K1`)

| Người kiểm (`K1` r2) | Phần việc kiểm (mới) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt | Gây thêm (`K1`) |
| --- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Tien` | L4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| `Vinh` | L5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| `Quy` | L1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| `Phong` | L2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| `Khoa` | L3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Bảng 3 · Đánh giá mức đạt mục tiêu cải thiện Vòng 1 → Vòng 2

Công thức Rubric: `Tỷ lệ đạt = clamp((số_vòng_2 − số_vòng_1) / (mục_tiêu − số_vòng_1), 0, 1)`. Giữ nguyên, xấu đi hoặc thiếu số liệu = `0`.

| Thành viên | Chỉ số & đơn vị đo | Số vòng 1 | Mục tiêu | Số vòng 2 | Tỷ lệ đạt (0–1) | Giải thích / Khác biệt ngữ cảnh |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| `Tien` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` |
| `Vinh` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` |
| `Quy` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` |
| `Phong` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` |
| `Khoa` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` | `[TODO]` |
| **Trung bình nhóm** | — | — | — | — | **`[TODO]`** | Ước tính điểm cải thiện = `7 × TB` = `[TODO]` |

## Ba kết luận có số liệu (bắt buộc theo khuôn v1)

1. `[TODO: biến động tổng lỗi / tỷ lệ lỗi từ vòng 1 sang vòng 2, có tử số & mẫu số]`
2. `[TODO: tác động của cổng QC checks.py (bao nhiêu lỗi có co_bi_script_co = co vs khong)]`
3. `[TODO: nhận xét về hiệu quả hành động cá nhân và lỗi còn cần lưu ý ở vòng nghiệm thu QC 5]`

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp nhằm cải thiện quy trình, **không** dùng để xếp hạng cá nhân.
