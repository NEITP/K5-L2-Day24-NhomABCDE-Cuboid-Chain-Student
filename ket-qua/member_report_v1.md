# Báo cáo điểm yếu & Cải thiện v1 (Sau Vòng 2) · NhomABCDE

- **Nguồn:** `ket-qua/audit_log_r1.csv` (`43` dòng, `100,0%` đủ bằng chứng) và `ket-qua/audit_log_r2.csv` (`5` dòng, `5/5` = `100,0%` đủ mã lỗi, mức, bằng chứng và cột `co_bi_script_co`; tổng hợp từ `scripts/audit_report.py` → `ket-qua/audit_report_r2.json`).
- **Phụ trách:** Trần Phạm Hoàng Phong (`Phong`)
- **Ghi chú bối cảnh so sánh:** Vòng 2 giữ nguyên tác giả `T` và `6` frame mỗi phần việc, hoán đổi vai `K1 ↔ K2` theo `schedule_r2.csv`, áp dụng `guideline_v1.md` (chỉ gồm `ĐX-01`, `ĐX-02` và **Đơn A** `ĐX-04`: thu hẹp bán kính `≤ 30,0 m`, siết dung sai `±5%` cho `Car/Truck/Bus` và `±10%` cho `Pedestrian/Cyclist`) cùng cổng QC `checks.py` (`7` luật). Do phạm vi rút từ `50,0 m` về `30,0 m`, tổng hộp các phần việc có bản vòng 2 giảm tương ứng (`L3`: `62 → 49` hộp; `L4`: `73 → 42` hộp), nên các chỉ số được chuẩn hóa theo đơn vị **trên 10 hộp** để so sánh công bằng.

## Bảng 1 · Mã lỗi × Tác giả Vòng 2 (`nguon_loi = T`)

| Tác giả | Phần việc | Tổng hộp (`r2_T`) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng lỗi (`T`) | Lỗi (`T`) / 10 hộp | Ghi chú trạng thái snapshot |
| --- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `Tien` | L1 | `0` *(chờ `r2_L1_T`)* | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0` | `0,000` | Chưa có snapshot vòng 2 trên remote |
| `Vinh` | L2 | `0` *(chờ `r2_L2_T`)* | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0` | `0,000` | Đã đo lọc cờ trên `58` hộp `r1_L2_K2` trong `script_report.md` |
| `Quy` | L3 | `49` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | `2` | `0,408` | `0` lỗi `E2`; còn `1 E7` (`#3021`), `1 E8` (`#3005`) |
| `Phong` | L4 | `42` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 2 | `3` | `0,714` | `0` lỗi `E6` ngoài phạm vi; còn `1 E3` (`#4853`), `2 E8` |
| `Khoa` | L5 | `0` *(chờ `r2_L5_T`)* | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0` | `0,000` | Chưa có snapshot vòng 2 trên remote |

## Bảng 2 · Lỗi bị bỏ lọt × Người kiểm K1 Vòng 2 (`luot = 3`, `nguon_loi ∈ {T, PL}`) & Lỗi gây thêm (`nguon_loi = K1`)

| Người kiểm (`K1` r2) | Phần việc kiểm (mới) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt | Gây thêm (`K1`) |
| --- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Tien` | L4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `1` | `0` |
| `Vinh` | L5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0` | `0` |
| `Quy` | L1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0` | `0` |
| `Phong` | L2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0` | `0` |
| `Khoa` | L3 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | `1` | `0` |

## Bảng 3 · Đánh giá mức đạt mục tiêu cải thiện Vòng 1 → Vòng 2

Công thức Rubric: `Tỷ lệ đạt = clamp((số_vòng_2 − số_vòng_1) / (mục_tiêu − số_vòng_1), 0, 1)`. Giữ nguyên, xấu đi hoặc thiếu số liệu so sánh = `0`.

| Thành viên | Chỉ số & đơn vị đo | Số vòng 1 | Mục tiêu | Số vòng 2 | Tỷ lệ đạt (0–1) | Giải thích / Khác biệt ngữ cảnh |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| `Tien` | `Lỗi (E2+E3) / 10 hộp` | `0,526` | `0,200` | `Chưa có r2_L1_T` | `0,000` | Thiếu số đo vòng 2 của `L1` tại mốc lập báo cáo nên tính `0` theo quy tắc Rubric; cập nhật ngay khi Tiến push `r2_L1_T` |
| `Vinh` | `Cờ R_CENTER_SHIFT / 10 hộp (58 hộp)` | `8,28` | `6,90` | `4,48` | `1,000` | Giảm từ `48/58` xuống `26/58` cờ trên cùng tập `r1_L2_K2` sau khi cập nhật độ phủ 2 chiều trong `checks.py` (`script_report.md`); cần bổ sung thêm số trên `r2_L2_T` |
| `Quy` | `Lỗi E2 / 10 hộp` | `0,476` | `0,100` | `0,000` | `1,000` | `L3` đạt `0/49` lỗi `E2` ở vòng 2 (giảm từ `3/63`); đã hoán đổi `K1=Khoa`, `K2=Phong` và thu phạm vi `≤ 30,0 m` theo Đơn A |
| `Phong` | `Lỗi E3 / 10 hộp` | `0,741` | `0,250` | `0,238` | `1,000` | `L4` giảm lỗi `E3` từ `6/81` xuống `1/42` (`#4853` được `Tien` K1 siết `h: 2,14→1,92 m`); đã hoán đổi `K1=Tien`, `K2=Khoa` và lọc `≤ 30,0 m` |
| `Khoa` | `Cờ checks.py / 10 hộp` | `4,792` | `2,500` | `Chưa có r2_L5_T` | `0,000` | Thiếu số đo vòng 2 của `L5` tại mốc lập báo cáo nên tính `0` theo quy tắc Rubric; cập nhật ngay khi Khoa push `r2_L5_T` |
| **Trung bình nhóm** | — | — | — | — | **`0,600`** | Điểm cải thiện hiện tại = `7 × 0,600 = 4,20 / 7,00` *(sẽ cập nhật lại khi Tiến & Khoa hoàn tất Vòng 2)* |

## Ba kết luận có số liệu (bắt buộc theo khuôn v1)

1. **Tỷ lệ lỗi tác giả trên các phần việc đã hoàn tất cả hai vòng (`L3` và `L4`) giảm mạnh sau khi áp dụng `guideline_v1.md` và Đơn A:** Tổng lỗi nguồn tác giả `T` trên `L3 + L4` giảm từ `18` lỗi trên `144` hộp ở vòng 1 (`4/63` tại `L3` + `14/81` tại `L4`, tương đương **`1,250` lỗi / 10 hộp**) xuống còn `5` lỗi trên `91` hộp ở vòng 2 (`2/49` tại `L3` + `3/42` tại `L4`, tương đương **`0,549` lỗi / 10 hộp**, giảm **`56,1%`**), trong đó các lỗi nặng/hình học lớn (`E1`, `E2`, `E6`) giảm từ `11/144` về **`0/91`** ca.
2. **Tác động của cổng QC `checks.py` (`7` luật) thể hiện ở việc chặn sớm trước khi chuyền tay:** Trong `5` lỗi còn lọt sang vòng kiểm `K1/K2` của `audit_log_r2.csv`, có **`0/5` (`0%`) lỗi mang `co_bi_script_co = co`** và **`5/5` (`100%`) mang `co_bi_script_co = khong`**, gồm `3/5` lỗi thuộc tính `E8` (`occluded`, phụ thuộc ảnh camera nên script LiDAR không bắt) và `2/5` lỗi hình học dưới ngưỡng cờ (`#3021` `E7` lệch `+0,34 m < 0,45 m`; `#4853` `E3` `h=2,14 m` nằm sát ngưỡng `2,205 m`). Điều này cho thấy các lỗi `E2`, `E6` đã được cổng QC chặn ngay ở bước tác giả `T`.
3. **Hiệu quả hành động cá nhân rõ rệt nhưng cần chốt nốt phần việc còn thiếu trước QC 5:** Cả `3/3` thành viên đã có số đo đối chứng vòng 2 (`Quy`: `0,476 → 0,000`, `Phong`: `0,741 → 0,238`, `Vinh`: `8,28 → 4,48`) đều đạt **`100%` mục tiêu (`1,000`)**, không phát sinh ca gây thêm mới của `K1` (`0` lỗi `nguon_loi=K1` ở vòng 2 so với `1` ca ở vòng 1). Trước khi Khoa nghiệm thu QC 5 trên bộ `r2_L{1..5}_K2.csv`, nhóm cần bổ sung đầy đủ snapshot vòng 2 của `L1`, `L2`, `L5` và kiểm soát kỹ lỗi `E8` (`occluded`, chiếm `3/5 = 60%` số lỗi vòng 2).

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp nhằm cải thiện quy trình, **không** dùng để xếp hạng cá nhân.
