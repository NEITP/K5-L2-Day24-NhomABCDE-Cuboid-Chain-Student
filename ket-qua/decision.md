# Biên bản quyết định nghiệm thu QC 5 · NhomABCDE

## 1. Thông tin lô đã khóa

- **Mã lô và nhóm:** `DAY24-NhomABCDE`
- **Task / Job và nguồn manifest:** `L1–L5` (`ket-qua/schedule_r2.csv`, SHA256 trong `ket-qua/session.md`)
- **Mốc commit bộ snapshot v1 (`r2_L{1..5}_K2.csv`):** `[TODO: git commit hash]`
- **Phiên bản guideline:** `guideline_v1.md`
- **Tổng số frame trong lô:** `30` (5 phần việc × 6 frame)
- **Đã đối chiếu đúng phiên bản và phạm vi (`≤ 50 m`):** `[TODO: Đã đối chiếu / Chưa]`
- **Seed bốc mẫu ngẫu nhiên:** `[TODO]`
- **Người ký (QA lead) & thời điểm:** Phùng Danh Khoa (`Khoa`) · `[TODO: HH:MM YYYY-MM-DD]`

## 2. Tổng hợp Mẫu cuboid (`ket-qua/qc5.csv`)

| Chỉ tiêu | Giá trị | Yêu cầu tối thiểu |
| --- | ---: | --- |
| Số cuboid duy nhất đã kiểm | `[TODO]` | `≥ 60` |
| Số cuboid ở phần việc ít mẫu nhất (`minPart`) | `[TODO]` | `≥ 10` |
| Số cuboid trong frame bẫy / frame khó (`traps`) | `[TODO]` | `≥ 6` |
| Độ phủ `Truck/Bus` & dải `> 30–50 m` (nếu có) | `[TODO: Đủ / K.A.D]` | Bắt buộc nếu lô có |
| Lỗi nặng (`severeBoxes`) | `[TODO]` | `0` để Release |
| Lỗi chính (`majorBoxes`) | `[TODO]` | `≤ 5%` (`≤ 3/60`) |
| Lỗi nhẹ (`minorBoxes`) | `[TODO]` | Theo dõi |
| Cuboid chờ phân xử (`pendingBoxes`) | `[TODO]` | `0` để Release |

- **Phân bổ mẫu theo phần việc:** L1 = `[TODO]`, L2 = `[TODO]`, L3 = `[TODO]`, L4 = `[TODO]`, L5 = `[TODO]`.
- **Tỷ lệ lỗi chính trong mẫu:** `[TODO: k/n = %]` *(khoảng tin cậy Wilson 95% từ `docs/qc5.html`: `[TODO]`%)*.

## 3. Tổng hợp Quét frame tìm E5 (`ket-qua/qc5-frames.csv`)

| Chỉ tiêu | Giá trị | Yêu cầu tối thiểu |
| --- | ---: | --- |
| Số frame trong danh sách quét chốt trước (`planned`) | `[TODO]` | `≥ 5` (`≥ 1` / phần việc) |
| Số frame đã quét (`scanned`) | `[TODO]` | `= planned` |
| Số frame có E5 đã xác minh (`e5Frames`) | `[TODO]` | Báo riêng `e5Frames / scanned` |
| Phát hiện E5 nặng (`≤ 30 m`) | `[TODO]` | `0` (`≥ 1` → **Rework ngay**) |
| Phát hiện E5 chính (`> 30–50 m`) | `[TODO]` | Ghi & giao xử lý |
| Phát hiện chờ phân xử (`pendingE5`) | `[TODO]` | `0` để Release |

- **Danh sách frame đã quét:** `[TODO: liệt kê đủ ≥ 1 frame mỗi phần việc L1–L5]`

## 4. Quyết định chính thức (đối chiếu với `docs/qc5.html`)

- **Quyết định:** **`[TODO: Release / Hold / Rework]`**
- **Căn cứ chi tiết (khớp hai file CSV):** `[TODO: chép kết quả tính từ docs/qc5.html và giải thích bằng số liệu]`
- **Hành động kế tiếp:** `[TODO: nếu Hold/Rework ghi rõ việc cần khắc phục; nếu Release ghi điều kiện bàn giao]`

## 5. Phụ lục số liệu hỗ trợ Slide 1 (Pre-label cost & Hiệu suất)

- **Chi phí sửa pre-label (`scripts/prelabel.py cost r0_L<n>.csv r2_L<n>_K2.csv`):**
  - Kept = `[TODO]` · Edited = `[TODO]` · Deleted = `[TODO]` · Added = `[TODO]`
  - `chi_phi_sua = 0,3×deleted + 1×added + 0,5×edited` = `[TODO]` · `tiet_kiem` = `[TODO]`
- **Hiệu suất gán & kiểm:** `[TODO: tổng cuboid v1]` hộp × 60 / `[TODO: tổng phút 2 vòng]` phút = **`[TODO]` cuboid/giờ**.
- **Số hộp trong 30 m (trước/sau nếu áp Đơn A):** `[TODO]`.
