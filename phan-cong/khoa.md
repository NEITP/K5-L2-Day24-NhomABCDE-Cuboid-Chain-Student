# Phân công nhiệm vụ · Phùng Danh Khoa (QA lead · Nghiệm thu QC 5)

- **Thành viên:** Phùng Danh Khoa (`2A202603206`) · Bí danh dùng trong lịch/audit: `Khoa`
- **Branch làm việc:** `feat/qa-khoa`
- **Vai phụ trách cả buổi:** **QA lead · Lấy mẫu & Nghiệm thu QC 5, đo chi phí pre-label và hiệu suất**
- **Phần việc gán nhãn:**
  - Tác giả (**T**): **L5** (6 frame cuối · CVAT task đặt trên máy Khoa)
  - Vòng 1: kiểm **L4** (`K1`, trên máy Phong) · kiểm **L3** (`K2`, trên máy Quý)
  - Vòng 2: kiểm **L3** (`K1`, trên máy Quý) · kiểm **L4** (`K2`, trên máy Phong)

---

## 1. Tệp thuộc quyền quản lý trên branch `feat/qa-khoa`

- `ket-qua/qc5.csv` (mẫu **≥ 60 cuboid** duy nhất trong `≤ 50 m`, đủ hạn ngạch toàn nhóm)
- `ket-qua/qc5-frames.csv` (nhật ký quét frame tìm lỗi thiếu vật `E5`, **≥ 1 frame mỗi phần việc**)
- `ket-qua/decision.md` (hoặc xuất `ket-qua/qc5.pdf` từ `docs/qc5.html` — chứa quyết định `Release` / `Hold` / `Rework` kèm căn cứ, khoảng tin cậy Wilson 95% và người ký)
- `ket-qua/snapshots/r0_L5.csv`, `r1_L5_{T,K1,K2}.csv`, `r2_L5_{T,K1,K2}.csv` (7 snapshot phần việc L5)

---

## 2. Quy trình thực hiện từng chặng

### Trước buổi & T1–T2 (14:00–14:45)
1. Checkout branch:
   ```sh
   git fetch origin
   git checkout feat/qa-khoa
   ```
2. Kiểm tra môi trường & CVAT local:
   ```sh
   python check_setup.py --cvat-url http://localhost:8080 --cvat-user TEN_DANG_NHAP --data-vf "DUONG_DAN_DATA_VF"
   ```
3. Tách 6 frame của **L5** từ `schedule.csv`, tạo task CVAT 3D trên máy mình, chạy PointPillars bằng `best_config.json` chung, đẩy pre-label và xuất `ket-qua/snapshots/r0_L5.csv`.

### T3 (14:45–15:30) · Dây chuyền vòng 1 & Đo chi phí Pre-label
- **Lượt 1 (T · L5):** Sửa pre-label L5 theo `guideline_v0.md` (chế độ **Shape**) → xuất `ket-qua/snapshots/r1_L5_T.csv`.
- **Lượt 2 (K1 · L4):** Sang máy **Phong** kiểm L4, gửi lỗi (`round=1, lat=L4, luot=2, nguon_loi=T/PL`) cho **Phong** → xuất `r1_L4_K1.csv` trên máy Phong.
- **Lượt 3 (K2 · L3):** Sang máy **Quý** kiểm L3 (bắt cả lỗi K1 của Phong nếu có), gửi lỗi (`round=1, lat=L3, luot=3, nguon_loi=T/K1/PL`) cho **Phong** → xuất `r1_L3_K2.csv` trên máy Quý.
- Cuối vòng 1, đo chi phí sửa pre-label cho các phần việc (phục vụ Slide 1):
  ```sh
  python scripts/prelabel.py cost ket-qua/snapshots/r0_L5.csv ket-qua/snapshots/r1_L5_K2.csv
  ```

### T4–T6 (15:30–17:10) · Chốt mục tiêu & Dây chuyền vòng 2 có cổng QC
- Ở T5: tự chốt **1 điểm yếu + 1 hành động + mục tiêu vòng 2** gửi cho **Phong** (`member_report_v0.md`).
- Ở T6: chạy `checks.py` trước mỗi lần chuyền tay!
  - **Lượt 1 (T · L5):** Sửa theo `guideline_v1.md` + qua cổng QC → xuất `r2_L5_T.csv`.
  - **Lượt 2 (K1 · L3):** Sang máy **Quý** kiểm L3, gửi audit (có cột `co_bi_script_co`) cho Phong → xuất `r2_L3_K1.csv`.
  - **Lượt 3 (K2 · L4):** Sang máy **Phong** kiểm L4, gửi audit cho Phong → xuất `r2_L4_K2.csv`.

### T7 (17:10–17:20) · Nghiệm thu QC 5 (trọng tâm 10đ Rubric)
1. **Khóa bộ bản nhãn v1:** Dùng đúng bộ `ket-qua/snapshots/r2_L{1..5}_K2.csv` và ghi lại mốc commit vào `decision.md`.
2. **Lấy mẫu cuboid vào `ket-qua/qc5.csv`** (bốc ngẫu nhiên và ghi lại seed):
   - Tổng **≥ 60 hộp duy nhất** trong `≤ 50 m` khớp đúng bộ snapshot v1.
   - Mỗi phần việc `L1…L5` có **≥ 10 hộp**.
   - **≥ 6 hộp** ở các frame bẫy / frame khó do Coach chỉ định.
   - Có **≥ 1 `Truck` hoặc `Bus`** và có mẫu ở dải **`> 30–50 m`** (nếu lô có các hộp này).
   - Mỗi hộp tính 1 lần theo mức lỗi cao nhất đã xác minh; ca vướng đề xuất `cho_duyet` ghi `ambiguous_pending=yes`.
3. **Quét frame tìm E5 vào `ket-qua/qc5-frames.csv`:**
   - Chốt trước danh sách **≥ 5 frame** (**≥ 1 frame/phần việc**, ưu tiên frame thưa hoặc trống hộp).
   - Quét toàn bộ frame tìm vật bị bỏ sót (`E5`): vật ở **`≤ 30 m`** là **lỗi nặng**, **`> 30–50 m`** là **lỗi chính**.
4. **Tính quyết định bằng `docs/qc5.html`:**
   - Mở `docs/qc5.html` bằng trình duyệt, nhập đầy đủ tổng từ 2 file CSV → bấm **Tính quyết định**.
   - Quy tắc ưu tiên:
     1. Có **≥ 1 lỗi nặng** trong mẫu hộp **HOẶC ≥ 1 E5 nặng (`≤ 30 m`)** đã xác minh ở lượt quét → **`Rework`** (dù mẫu hộp đạt).
     2. Thiếu hạn ngạch, mâu thuẫn số liệu, quét chưa đủ danh sách hoặc còn ca chờ phân xử → **`Hold`**.
     3. Lỗi chính trong mẫu hộp **`> 5%`** (ví dụ `≥ 4/60`) → **`Rework`**.
     4. Còn lại → **`Release`**.
   - Điền kết quả + khoảng tin cậy Wilson 95% vào `ket-qua/decision.md` (hoặc in `ket-qua/qc5.pdf` — **không chèn ảnh camera/CVAT/BEV**).
5. **Đo hiệu suất & công sửa v1:** Tính `số cuboid trong v1 × 60 / tổng số phút gán & kiểm 2 vòng`, chạy `prelabel.py cost r0_L<n>.csv r2_L<n>_K2.csv` cho báo cáo Slide 1.

### T8–T9 (17:20–18:00)
- Phối hợp **Tiến** điền số bảng Gold vào `ket-qua/gold_report.md`.
- Chuẩn bị số liệu **Slide 1 (Gói frame & chi phí pre-label)** và cùng **Quý** làm **Slide 5 (Quyết định QC 5 & bài học từ Gold)** gửi **Tiến** ghép `present.pdf`.
- Làm **Exit Ticket** cá nhân (3 câu).
- Push branch `feat/qa-khoa` và mở PR về `main`.

---

## 3. Gói 6 frame được chia từ `Data-VF.zip` (phần việc `L5` · `sequence_05`)

> `SHA256` danh sách 30 frame toàn nhóm: `8ded3676e855b847001545205b205eb5ab9c10e0bdc6a369200ee16f19e12e29`
> *(Lưu ý: `Data-VF.zip` có đặt mật khẩu giải nén của Coach; giải nén xong vào `data/Data-VF` trước khi chạy lệnh.)*

| Mã frame | Tệp LiDAR `.bin` tương ứng |
| :---: | --- |
| `s05f05` | `sequence_05/lidar/1616451347301.bin` |
| `s05f15` | `sequence_05/lidar/1616451357301.bin` |
| `s05f25` | `sequence_05/lidar/1616451379800.bin` |
| `s05f35` | `sequence_05/lidar/1616451390800.bin` |
| `s05f45` | `sequence_05/lidar/1616451401299.bin` |
| `s05f55` | `sequence_05/lidar/1616451411299.bin` |

### Nội dung file `frames_L5.txt` (tạo trong repo Day 14 để dựng task & chạy PointPillars)

```text
s05f05
s05f15
s05f25
s05f35
s05f45
s05f55
```

### Lệnh dựng task CVAT 3D & nạp pre-label cho `L5`

```sh
# 1. Tại thư mục repo Day 14:
python scripts/vf_cvat.py prelabel --student DAY24-NhomABCDE-L5 --task A --data "DUONG_DAN_DATA_VF" --frames frames_L5.txt --host http://localhost:8080 --user TEN_DANG_NHAP
python scripts/pp_prelabel.py --data "DUONG_DAN_DATA_VF" --frames frames_L5.txt --out local/pp_L5.json

# 2. Chép local/pp_L5.json sang repo Day 24 rồi chạy:
python scripts/prelabel.py to-csv local/pp_L5.json --out local/pre_L5.csv
python scripts/prelabel.py push local/pre_L5.csv --host http://localhost:8080 --user TEN_DANG_NHAP --task <TASK_ID_L5>
python scripts/export_snapshot.py --host http://localhost:8080 --user TEN_DANG_NHAP --task <TASK_ID_L5> --out ket-qua/snapshots/r0_L5.csv
```
