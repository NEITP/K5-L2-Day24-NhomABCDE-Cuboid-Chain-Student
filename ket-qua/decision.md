# Biên bản quyết định nghiệm thu QC 5 · NhomABCDE

## 1. Thông tin lô đã khóa

- **Mã lô và nhóm:** `DAY24-NhomABCDE`
- **Task / Job và nguồn manifest:** `L1–L5 · schedule_r2.csv (session.md)`
- **Mốc commit bộ snapshot v1 (`r2_L{1..5}_K2.csv`):** `main · 35/35 snapshot (L1, L3, L4, L5 đã khóa CVAT; L2 K1/K2 ngoại tuyến chờ xác nhận)`
- **Phiên bản guideline:** `guideline_v1.md (Đơn A; ĐX-03 cho_duyet)`
- **Tổng số frame trong lô:** `30` (5 phần việc × 6 frame)
- **Đã đối chiếu đúng phiên bản và phạm vi (`≤ 30 m · Đơn A`):** `Chưa` *(do `r2_L2_K1/K2` là bản ngoại tuyến chờ Phong & Quý xác nhận trên CVAT; `L1, L3, L4, L5` đã đối chiếu trực tiếp trên `r2_L*_K2.csv`)*
- **Hai CSV khớp phạm vi, không trùng và có bằng chứng theo luật:** `Có`
- **Seed bốc mẫu ngẫu nhiên:** `2403`
- **Người ký (QA lead) & thời điểm:** Phùng Danh Khoa (`Khoa`) · cập nhật đồng bộ `main` `2026-12-11`

## 2. Tổng hợp Mẫu cuboid (`ket-qua/qc5.csv` · đối chiếu trên `r2_L{1..5}_K2.csv`)

| Chỉ tiêu | Giá trị | Yêu cầu tối thiểu |
| --- | ---: | --- |
| Số cuboid duy nhất đã kiểm | `64` | `≥ 60` |
| Số cuboid ở phần việc ít mẫu nhất (`minPart`) | `12` | `≥ 10` |
| Số cuboid trong frame bẫy / frame khó (`traps`) | `15` | `≥ 6` |
| Độ phủ `Truck/Bus` & dải `> 30–50 m` (nếu có) | Đủ / K.A.D (`Truck/Bus`: 8, `> 30–50 m`: K.A.D do Đơn A `≤ 30 m`) | Bắt buộc nếu lô có |
| Lỗi nặng (`severeBoxes`) | `0` | `0` để Release |
| Lỗi chính (`majorBoxes`) | `3` | `≤ 5%` (`≤ 3/60`) |
| Lỗi nhẹ (`minorBoxes`) | `5` | Theo dõi *(L1: 2, L4: 3; 8 ca E8 của L2 đã bật `occluded=1` trong `r2_L2_K2`)* |
| Cuboid chờ phân xử (`pendingBoxes`) | `2` | `0` để Release |

- **Phân bổ mẫu theo phần việc:** L1 = `12`, L2 = `12`, L3 = `14`, L4 = `12`, L5 = `14`.
- **Tỷ lệ lỗi chính trong mẫu:** `3/64 = 4,69%` *(khoảng tin cậy Wilson 95% từ `docs/qc5.html`: `1,6–12,9%`)* — gồm `3` ca trên `r2_L4_K2.csv` (`QC039` `s04f05 #4852` E7 cụt mũi `l=3,80 m`; `QC045` `s04f25 #4887` E3 cắt nóc `h=1,60 m`; `QC050` `s04f55 #4922` E3 cắt nóc `h=1,40 m`).

## 3. Tổng hợp Quét frame tìm E5 (`ket-qua/qc5-frames.csv`)

| Chỉ tiêu | Giá trị | Yêu cầu tối thiểu |
| --- | ---: | --- |
| Số frame trong danh sách quét chốt trước (`planned`) | `6` | `≥ 5` (`≥ 1` / phần việc) |
| Số frame đã quét (`scanned`) | `6` | `= planned` |
| Số frame có E5 đã xác minh (`e5Frames`) | `0` | Báo riêng `e5Frames / scanned` (`0/6`) |
| Phát hiện E5 nặng (`≤ 30 m`) | `0` | `0` (`≥ 1` → **Rework ngay**) |
| Phát hiện E5 chính (`> 30–50 m`) | `0` | Ghi & giao xử lý |
| Phát hiện chờ phân xử (`pendingE5`) | `0` | `0` để Release |

- **Danh sách frame đã quét:** `L1:s01f35`, `L2:s02f45`, `L3:s03f25`, `L3:s03f35`, `L4:s04f45`, `L5:s05f55` (đối chiếu đủ `r2_L{1..5}_K2.csv`).

## 4. Quyết định chính thức (đối chiếu với `docs/qc5.html`)

- **Quyết định:** **`Hold`**
- **Căn cứ chi tiết (khớp nguyên văn `docs/qc5.html` và hai file CSV):** `Hold · Xác minh phiên bản và phạm vi của phát hiện. Lỗi chính trong mẫu: 3/64 (4,69%) (khoảng tin cậy 95%: 1,6–12,9%). Frame có E5 xác minh: 0/6 frame đã quét.` *(Đồng thời ngay cả sau khi khóa L2 trên CVAT, lô vẫn còn `2` ca chờ phân xử `ĐX-03` nên giữ `Hold` cho đến khi Coach phân xử.)*
- **Hành động kế tiếp để chuyển `Hold → Release`:**
  1. Phong (`K1`) và Quý (`K2`) xác nhận & xuất lại `r2_L2_K1/K2.csv` trực tiếp trên CVAT Task `#39` (đối chiếu 2 ID ngoại tuyến `L2R2_01/02` và kiểm đáy `s02f05 #4395`), sau đó QA soát lại mẫu khóa `L2`.
  2. Coach phân xử/đóng `ĐX-03` (`s03f15 #3023`, `#3029` tại L3).
  3. *(Khuyến nghị chất lượng)* Phong kiểm sửa `3` ca chính còn tồn trên `r2_L4_K2` (`#4852`, `#4887`, `#4922`) và `2` đáy `> 0,20 m` (`#4871`, `#4915`) trước khi mở khóa giao lô.

## 5. Phụ lục số liệu hỗ trợ Slide 1 (Pre-label cost & Hiệu suất)

- **Chi phí sửa pre-label (`scripts/prelabel.py cost r0_L<n>.csv r2_L<n>_K2.csv`):**
  - Kept = `128` · Edited = `51` · Deleted = `222` · Added = `39`
  - `chi_phi_sua = 0,3×deleted + 1×added + 0,5×edited` = `131,1` · `tiet_kiem` = **`39,9%` (`0,399`)**
- **Hiệu suất gán & kiểm:** `218` hộp × 60 / `85` phút = **`153,88` cuboid/giờ**.
- **Số hộp trong 30 m (trước/sau Đơn A):** Trước = `217` hộp · Sau = `218` hộp (chênh lệch `+1` hộp).
