# Biên bản quyết định nghiệm thu QC 5 · NhomABCDE

## 1. Thông tin lô đã khóa

- **Mã lô và nhóm:** `DAY24-NhomABCDE`
- **Task / Job và nguồn manifest:** `L1–L5 · schedule_r2.csv (session.md)`
- **Mốc commit bộ snapshot v1 (`r2_L{1..5}_K2.csv`):** `L1:1da7f0c L3:630819c L5:v1 (chờ L2,L4)`
- **Phiên bản guideline:** `guideline_v1.md (Đơn A; ĐX-03 cho_duyet)`
- **Tổng số frame trong lô:** `30` (5 phần việc × 6 frame)
- **Đã đối chiếu đúng phiên bản và phạm vi (`≤ 30 m · Đơn A`):** `Chưa`
- **Seed bốc mẫu ngẫu nhiên:** `2403`
- **Người ký (QA lead) & thời điểm:** Phùng Danh Khoa (Khoa) · `00:12 2026-12-11`

## 2. Tổng hợp Mẫu cuboid (`ket-qua/qc5.csv`)

| Chỉ tiêu | Giá trị | Yêu cầu tối thiểu |
| --- | ---: | --- |
| Số cuboid duy nhất đã kiểm | `64` | `≥ 60` |
| Số cuboid ở phần việc ít mẫu nhất (`minPart`) | `12` | `≥ 10` |
| Số cuboid trong frame bẫy / frame khó (`traps`) | `15` | `≥ 6` |
| Độ phủ `Truck/Bus` & dải `> 30–50 m` (nếu có) | Đủ / K.A.D (`Truck/Bus`: 8, `> 30–50 m`: K.A.D do Đơn A ≤ 30 m) | Bắt buộc nếu lô có |
| Lỗi nặng (`severeBoxes`) | `0` | `0` để Release |
| Lỗi chính (`majorBoxes`) | `3` | `≤ 5%` (`≤ 3/60`) |
| Lỗi nhẹ (`minorBoxes`) | `13` | Theo dõi |
| Cuboid chờ phân xử (`pendingBoxes`) | `2` | `0` để Release |

- **Phân bổ mẫu theo phần việc:** L1 = `12`, L2 = `12`, L3 = `14`, L4 = `12`, L5 = `14`.
- **Tỷ lệ lỗi chính trong mẫu:** `3/64 = 4,69%` *(khoảng tin cậy Wilson 95% từ `docs/qc5.html`: `1,6–12,9`%)*.

## 3. Tổng hợp Quét frame tìm E5 (`ket-qua/qc5-frames.csv`)

| Chỉ tiêu | Giá trị | Yêu cầu tối thiểu |
| --- | ---: | --- |
| Số frame trong danh sách quét chốt trước (`planned`) | `6` | `≥ 5` (`≥ 1` / phần việc) |
| Số frame đã quét (`scanned`) | `6` | `= planned` |
| Số frame có E5 đã xác minh (`e5Frames`) | `0` | Báo riêng `e5Frames / scanned` (`0/6`) |
| Phát hiện E5 nặng (`≤ 30 m`) | `0` | `0` (`≥ 1` → **Rework ngay**) |
| Phát hiện E5 chính (`> 30–50 m`) | `0` | Ghi & giao xử lý |
| Phát hiện chờ phân xử (`pendingE5`) | `0` | `0` để Release |

- **Danh sách frame đã quét:** `L1:s01f35`, `L2:s02f45`, `L3:s03f25`, `L3:s03f35`, `L4:s04f45`, `L5:s05f55`

## 4. Quyết định chính thức (đối chiếu với `docs/qc5.html`)

- **Quyết định:** **`Hold`**
- **Căn cứ chi tiết (khớp hai file CSV):** Hold · Xác minh phiên bản và phạm vi của phát hiện. Lỗi chính trong mẫu: 3/64 (4,69%) (khoảng tin cậy 95%: 1,6–12,9%). Frame có E5 xác minh: 0/6 frame đã quét.
- **Hành động kế tiếp:** (1) Vinh hoàn tất & đẩy `r2_L2_{K1,K2}.csv` (bổ sung `occluded=1` cho `8` ca `E8` trên L2); (2) Phong hoàn tất `r2_L4_{T,K1,K2}.csv` theo Đơn A (sửa `s04f05 #4858` `E3`, `3` lỗi chính `QC039/QC045/QC050`, `8` đáy `> 0,20 m` và `occluded=1`) + gom `audit_log_r2.csv` (đã có `audit_L5_r2.csv`); (3) Coach phân xử/đóng `ĐX-03` (`s03f15 #3023`, `#3029`); (4) Khóa mốc commit v1 chung đủ 5/5 phần việc trên `main` rồi tính lại `docs/qc5.html` để chuyển `Hold → Release`.

## 5. Phụ lục số liệu hỗ trợ Slide 1 (Pre-label cost & Hiệu suất)

- **Chi phí sửa pre-label (`scripts/prelabel.py cost r0_L<n>.csv r2_L<n>_K2.csv`):**
  - Kept = `128` · Edited = `51` · Deleted = `222` · Added = `39`
  - `chi_phi_sua = 0,3×deleted + 1×added + 0,5×edited` = `131,1` · `tiet_kiem` = `39,9% (0.399)`
- **Hiệu suất gán & kiểm:** `218` hộp × 60 / `85` phút = **`153,88` cuboid/giờ**.
- **Số hộp trong 30 m (trước/sau nếu áp Đơn A):** Trước = `217` hộp · Sau = `218` hộp (chênh lệch `+1` hộp).
