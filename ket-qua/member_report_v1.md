# Báo cáo điểm yếu & Cải thiện v1 (Sau Vòng 2) · NhomABCDE

- **Nguồn:** `ket-qua/audit_log_r1.csv` (`58` dòng, `100,0%` đủ bằng chứng, phủ đủ `L1–L5`) và `ket-qua/audit_log_r2.csv` (`13` dòng, `13/13 = 100,0%` đủ mã lỗi, mức, bằng chứng và cột `co_bi_script_co`; tổng hợp từ `scripts/audit_report.py` → `ket-qua/audit_report_r1.json`, `ket-qua/audit_report_r2.json` và `ket-qua/flags_eval_r2.csv`).
- **Phụ trách:** Trần Phạm Hoàng Phong (`Phong`)
- **Ghi chú bối cảnh so sánh:** Vòng 2 giữ nguyên tác giả `T` và `6` frame mỗi phần việc, hoán đổi vai `K1 ↔ K2` theo `schedule_r2.csv`, áp dụng `guideline_v1.md` (chỉ gồm `ĐX-01`, `ĐX-02` và **Đơn A** `ĐX-04`: thu hẹp bán kính `≤ 30,0 m`, siết dung sai `±5%` cho `Car/Truck/Bus` và `±10%` cho `Pedestrian/Cyclist`) cùng cổng QC `checks.py` (`7` luật). Do phạm vi rút từ `50,0 m` về `30,0 m`, tổng hộp toàn nhóm giảm từ `357` (`r1_T`) xuống `218` (`r2_T`), nên mọi chỉ số được chuẩn hóa theo đơn vị **trên 10 hộp** trên cùng định nghĩa để so sánh công bằng. Riêng hai bản `r2_L2_K1/K2` là bản ngoại tuyến chờ Phong và Quý xác nhận trên CVAT (không tự ghi thành lỗi audit của người kiểm).

## Bảng 1 · Mã lỗi × Tác giả Vòng 2 (`nguon_loi = T`)

| Tác giả | Phần việc | Tổng hộp (`r2_T`) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng lỗi (`T`) | Lỗi (`T`) / 10 hộp | Ghi chú trạng thái snapshot vòng 2 |
| --- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `Tien` | L1 | `42` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 | `6` | `1,429` | `0` lỗi `E2/E3` (`max|đáy| = 0,139 m`); `6` ca `E8` (`occluded`) do `Quy` K1 bật |
| `Vinh` | L2 | `39` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0` *(chờ duyệt)* | `0,000` | `r2_L2_K1/K2` là bản ngoại tuyến chờ `Phong`/`Quy` xác nhận CVAT; đo cải thiện `R_CENTER_SHIFT` trên cùng `58` hộp |
| `Quy` | L3 | `49` | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | `2` | `0,408` | `0` lỗi `E2`; còn `1 E7` (`#3021`, `x: 3,06→2,72 m`), `1 E8` (`#3005`) |
| `Phong` | L4 | `42` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 2 | `3` | `0,714` | `0` lỗi `E6`; còn `1 E3` (`#4853`, `h: 2,14→1,92 m`), `2 E8` (`#4873`, `#4906`) |
| `Khoa` | L5 | `46` | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | `2` | `0,435` | `0` lỗi `E2/E3/E6`; `2` ca `E8` (`s05f45/p4, p11`) do `Vinh` K1 bật; `12` cờ `checks.py` trên `r2_L5_T` |
| **Tổng (4 phần đã audit)** | **L1, L3–L5** | **179** | **0** | **0** | **1** | **0** | **0** | **0** | **1** | **11** | **13** | **0,726** | `11/13` (`84,6%`) là `E8` camera; **`0/179` lỗi lớn `E1/E2/E6`** |

## Bảng 2 · Lỗi bị bỏ lọt × Người kiểm K1 Vòng 2 (`luot = 3`, `nguon_loi ∈ {T, PL}`) & Lỗi gây thêm (`nguon_loi = K1`)

| Người kiểm (`K1` r2) | Phần việc kiểm (mới) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt | Gây thêm (`K1`) |
| --- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Tien` | L4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | `1` | `0` |
| `Vinh` | L5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0` | `0` |
| `Quy` | L1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0` | `0` |
| `Phong` | L2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | `0` | `0` |
| `Khoa` | L3 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | `1` | `0` |

## Bảng 3 · Đánh giá mức đạt mục tiêu cải thiện Vòng 1 → Vòng 2 (đủ 5/5 thành viên)

Công thức Rubric: `Tỷ lệ đạt = clamp((số_vòng_2 − số_vòng_1) / (mục_tiêu − số_vòng_1), 0, 1)`. Mọi thành viên đều đo hai vòng trên **cùng định nghĩa, đơn vị và phiên bản công cụ**.

| Thành viên | Chỉ số & đơn vị đo | Số vòng 1 | Mục tiêu | Số vòng 2 | Tỷ lệ đạt (0–1) | Giải thích / Khác biệt ngữ cảnh |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| `Tien` | `Lỗi (E2+E3) / 10 hộp` | `1,404` *(mốc CR: `0,526`)* | `0,200` | `0,000` | `1,000` | `L1` đạt `0/42` lỗi `E2/E3` ở vòng 2 (`max|đáy| = 0,139 m`, `0` vi phạm Đơn A; giảm từ `8/57` sau khi gom đủ `L1`); đạt `100%` theo cả hai mốc `1,404` và `0,526`. Hoán đổi `K1=Quy`, `K2=Vinh`, thu phạm vi `≤ 30,0 m`. |
| `Vinh` | `Cờ R_CENTER_SHIFT / 10 hộp (58 hộp)` | `8,28` | `6,90` | `4,48` | `1,000` | Giảm từ `48/58` xuống `26/58` cờ trên cùng tập `r1_L2_K2` sau khi thêm kiểm tra độ phủ 2 chiều trong `checks.py` (`script_report.md`); trên `r2_L2_T` (`39` hộp `≤ 30 m`) còn `20` cờ (`5,13/10 hộp`). |
| `Quy` | `Lỗi E2 / 10 hộp` | `0,476` | `0,100` | `0,000` | `1,000` | `L3` đạt `0/49` lỗi `E2` ở vòng 2 (giảm từ `3/63`); hoán đổi `K1=Khoa`, `K2=Phong`, thu phạm vi `≤ 30,0 m` theo Đơn A. |
| `Phong` | `Lỗi E3 / 10 hộp` | `0,741` | `0,250` | `0,238` | `1,000` | `L4` giảm lỗi `E3` từ `6/81` xuống `1/42` (`#4853` được `Tien` K1 siết `h: 2,14→1,92 m`); hoán đổi `K1=Tien`, `K2=Khoa`, lọc `≤ 30,0 m`. |
| `Khoa` | `Cờ checks.py / 10 hộp` | `3,125` *(trước lọc: `4,792`)* | `2,500` | `2,609` | `0,826` | Đo trên **cùng phiên bản `checks.py` hiện hành** (`flags_eval_r1/r2.csv`): `r1_L5_T` có `30/96 = 3,125` cờ/10 hộp → `r2_L5_T` giảm còn `12/46 = 2,609` cờ/10 hộp (`(2,609−3,125)/(2,500−3,125) = 0,826`; nếu so mốc trước lọc `4,792` đạt `0,952`). Hoán đổi `K1=Vinh`, `K2=Tien`, thu phạm vi `≤ 30,0 m`. |
| **Trung bình nhóm** | — | — | — | — | **`0,965`** | Điểm cải thiện ước tính theo Rubric = `7 × 0,965 =` **`6,76 / 7,00`** *(ghi chú bảo thủ: dùng mốc `3,125` cùng phiên bản `checks.py` cho Khoa)*. |

## Ba kết luận có số liệu (bắt buộc theo khuôn v1)

1. **Lỗi hình học lớn (`E1`, `E2`, `E6`) giảm về `0` sau khi áp dụng `guideline_v1.md`, Đơn A và cổng QC:** Trên `4` phần việc có audit đầy đủ cả hai vòng (`L1`, `L3`, `L4`, `L5`), tổng lỗi hình học lớn `E1+E2+E6` nguồn tác giả `T` giảm từ **`20/297` hộp (`0,673` lỗi/10 hộp)** ở vòng 1 xuống **`0/179` hộp (`0,000`)** ở vòng 2; riêng `L3 + L4` giảm tổng lỗi tác giả `T` **`56,1%`** (`1,250 → 0,549` lỗi/10 hộp) và toàn nhóm không phát sinh ca gây thêm mới của `K1` (`0` ca so với `1` ca ở vòng 1).
2. **Cổng QC `checks.py` (`7` luật) chặn sạch `E2/E6` ngay bước tác giả `T`, phần còn lọt chủ yếu là `E8` cần camera:** Trong `13` dòng của `audit_log_r2.csv`, có **`0/13` (`0%`) lỗi mang `co_bi_script_co = co`** và **`13/13` (`100%`) mang `co_bi_script_co = khong`**, trong đó **`11/13` (`84,6%`)** là lỗi nhẹ `E8` (`occluded`, cần đối chiếu ảnh camera) và `2/13` là lỗi hình học nằm ngoài ngưỡng/bị loại trừ do che khuất (`#3021` `E7` đã bật `occluded=1`; `#4853` `E3` `h=2,137 m` trong trần `2,205 m`).
3. **Cả `5/5` thành viên đều cải thiện rõ rệt trên cùng đơn vị đo (`trung bình 0,965` = `6,76/7,00` điểm), nhưng nhóm vẫn cần chốt kiểm camera `E8` và xác nhận CVAT cho `L2`:** `4/5` thành viên (`Tien`, `Vinh`, `Quy`, `Phong`) đạt `100%` mục tiêu (`1,000`) và `Khoa` đạt `82,6%` (`0,826`, giảm cờ `checks.py` từ `3,125 → 2,609` trên `10` hộp). Bước tồn đọng duy nhất về dây chuyền là xác nhận `r2_L2_K1/K2` trên CVAT và siết checklist kiểm `occluded` bằng camera ở lượt `T` để cắt `84,6%` lỗi tồn đọng.

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp nhằm cải thiện quy trình, **không** dùng để xếp hạng cá nhân.
