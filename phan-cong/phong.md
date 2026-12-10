# Phân công nhiệm vụ · Trần Phạm Hoàng Phong (Audit lead · Báo cáo điểm yếu)

- **Thành viên:** Trần Phạm Hoàng Phong (`2A202603198`) · Bí danh dùng trong lịch/audit: `Phong`
- **Branch làm việc:** `feat/audit-phong`
- **Vai phụ trách cả buổi:** **Audit lead · Gom nhật ký kiểm 2 vòng, phân tích điểm yếu & đo mục tiêu cải thiện**
- **Phần việc gán nhãn:**
  - Tác giả (**T**): **L4** (6 frame thứ tư · CVAT task đặt trên máy Phong)
  - Vòng 1: kiểm **L3** (`K1`, trên máy Quý) · kiểm **L2** (`K2`, trên máy Vinh)
  - Vòng 2: kiểm **L2** (`K1`, trên máy Vinh) · kiểm **L3** (`K2`, trên máy Quý)

---

## 1. Tệp thuộc quyền quản lý trên branch `feat/audit-phong`

- `ket-qua/audit_log_r1.csv` (đủ 13 cột, gom mọi dòng lỗi lượt 2 & lượt 3 của vòng 1)
- `ket-qua/audit_log_r2.csv` (đủ 14 cột — có thêm `co_bi_script_co` = `co`/`khong`)
- `ket-qua/member_report_v0.md` (báo cáo điểm yếu vòng 1 + mục tiêu cải thiện của 5 thành viên)
- `ket-qua/member_report_v1.md` (kết quả vòng 2, so sánh trên cùng cơ sở & tính % đạt mục tiêu cho 7đ Rubric)
- `ket-qua/snapshots/r0_L4.csv`, `r1_L4_{T,K1,K2}.csv`, `r2_L4_{T,K1,K2}.csv` (7 snapshot phần việc L4)
- File JSON phụ trợ: `ket-qua/audit_report_r1.json`, `ket-qua/audit_report_r2.json`

---

## 2. Quy trình thực hiện từng chặng

### Trước buổi & T1–T2 (14:00–14:45)
1. Checkout branch:
   ```sh
   git fetch origin
   git checkout feat/audit-phong
   ```
2. Kiểm tra môi trường & CVAT local:
   ```sh
   python check_setup.py --cvat-url http://localhost:8080 --cvat-user TEN_DANG_NHAP --data-vf "DUONG_DAN_DATA_VF"
   ```
3. Tách 6 frame của **L4** từ `schedule.csv`, tạo task CVAT 3D trên máy mình, chạy PointPillars bằng `best_config.json` chung, đẩy pre-label và xuất `ket-qua/snapshots/r0_L4.csv`.

### T3 (14:45–15:30) · Dây chuyền vòng 1 & Gom `audit_log_r1.csv`
- **Lượt 1 (T · L4):** Sửa pre-label L4 theo `guideline_v0.md` (chế độ **Shape**) → xuất `ket-qua/snapshots/r1_L4_T.csv`.
- **Lượt 2 (K1 · L3):** Sang máy **Quý** kiểm L3, ghi lỗi (`round=1, lat=L3, luot=2, nguon_loi=T/PL`) → xuất `r1_L3_K1.csv` trên máy Quý.
- **Lượt 3 (K2 · L2):** Sang máy **Vinh** kiểm L2 (bắt cả lỗi K1 của Quý nếu có), ghi lỗi (`round=1, lat=L2, luot=3, nguon_loi=T/K1/PL`) → xuất `r1_L2_K2.csv` trên máy Vinh.
- **Chuẩn hóa `ket-qua/audit_log_r1.csv` (12đ Rubric):**
  - Kiểm tra đúng tên bí danh (`Tien`, `Vinh`, `Quy`, `Phong`, `Khoa`) khớp 100% với `schedule.csv`.
  - Đảm bảo `luot` chỉ là `2` hoặc `3`; `muc` là `nang`/`chinh`/`nhe`; `da_sua` là `co`/`khong`; `nguon_loi` là `T`/`K1`/`PL`.
  - **≥ 90% số dòng** phải có đầy đủ `ma_loi`, `muc` và bằng chứng cụ thể ở cột `ghi_chu` (VD: `"đáy cao hơn mặt đường 0,45 m ở view bên"`).
  - Giữ đúng `box_id` từ snapshot mà người kiểm đang xem (`r1_L<n>_T.csv` cho lượt 2, `r1_L<n>_K1.csv` cho lượt 3; riêng `E5` để trống `box_id`).

### T4–T5 (15:30–16:30) · Hỗ trợ script & Viết `member_report_v0.md`
1. **Hỗ trợ T4:** Gửi cho **Vinh** danh sách mã lỗi lặp nhiều nhất từ `audit_log_r1.csv` và đóng góp 1 hàm `rule_*` cho `ket-qua/checks.py`.
2. **Chạy tổng hợp vòng 1 (T5):**
   ```sh
   python scripts/audit_report.py ket-qua/audit_log_r1.csv --schedule ket-qua/schedule.csv --out ket-qua/audit_report_r1.json
   ```
3. **Viết `ket-qua/member_report_v0.md`:**
   - Điền Bảng 1 (mã lỗi × tác giả) và Bảng 2 (lỗi bị bỏ lọt × K1 + số ca gây thêm).
   - Yêu cầu **cả 5 thành viên** chốt trước vòng 2: **1 điểm yếu có số + 1 hành động đo được + 1 mục tiêu vòng 2 khác số vòng 1** (cùng định nghĩa/đơn vị, ví dụ số lỗi trên 10 hộp hoặc % tỷ lệ lỗi).
   - **QUAN TRỌNG:** Tuyệt đối **KHÔNG xếp hạng cá nhân** (bị trừ −5đ) và mọi nhận xét phải có con số cụ thể (thiếu số bị trừ −5đ/câu).
   - Gửi danh sách lỗi lặp lại cả nhóm cho **Quý** làm bằng chứng trong `cr_form.csv`.

### T6 (16:30–17:10) · Dây chuyền vòng 2 & `member_report_v1.md`
- Chạy `checks.py` trước mỗi lần chuyền tay!
- **Lượt 1 (T · L4):** Sửa theo `guideline_v1.md` + qua cổng QC → xuất `r2_L4_T.csv`.
- **Lượt 2 (K1 · L2):** Sang máy **Vinh** kiểm L2 → xuất `r2_L2_K1.csv`.
- **Lượt 3 (K2 · L3):** Sang máy **Quý** kiểm L3 → xuất `r2_L3_K2.csv`.
- Gom `ket-qua/audit_log_r2.csv` (nhớ cột `co_bi_script_co` = `co`/`khong`) và chạy:
  ```sh
  python scripts/audit_report.py ket-qua/audit_log_r2.csv --schedule ket-qua/schedule_r2.csv --out ket-qua/audit_report_r2.json
  ```
- Hoàn thiện `ket-qua/member_report_v1.md` theo đúng công thức **7 điểm cải thiện** trong `RUBRIC.md`:
  - `Tỷ lệ đạt = clamp((vòng_2 − vòng_1) / (mục_tiêu − vòng_1), 0, 1)`
  - `Điểm cải thiện nhóm = 7 × trung bình tỷ lệ của cả 5 thành viên`
  - Ghi rõ các khác biệt về vai đã đổi (`K1 ↔ K2`), số hộp hoặc quy tắc mới khi diễn giải số đo.

### T7–T9 (17:10–18:00)
- Chuẩn bị số liệu **Slide 3 (Điểm yếu → Hành động → Kết quả cải thiện vòng 2 trước/sau)** gửi **Tiến** ghép `present.pdf`.
- Làm **Exit Ticket** cá nhân (3 câu).
- Push branch `feat/audit-phong` và mở PR về `main`.

---

## 3. Gói 6 frame được chia từ `Data-VF.zip` (phần việc `L4` · `sequence_04`)

> `SHA256` danh sách 30 frame toàn nhóm: `8ded3676e855b847001545205b205eb5ab9c10e0bdc6a369200ee16f19e12e29`
> *(Lưu ý: `Data-VF.zip` có đặt mật khẩu giải nén của Coach; giải nén xong vào `data/Data-VF` trước khi chạy lệnh.)*

| Mã frame | Tệp LiDAR `.bin` tương ứng |
| :---: | --- |
| `s04f05` | `sequence_04/lidar/1616617916000.bin` |
| `s04f15` | `sequence_04/lidar/1616617927000.bin` |
| `s04f25` | `sequence_04/lidar/1616617937001.bin` |
| `s04f35` | `sequence_04/lidar/1616617947000.bin` |
| `s04f45` | `sequence_04/lidar/1616617957001.bin` |
| `s04f55` | `sequence_04/lidar/1616617967000.bin` |

### Nội dung file `frames_L4.txt` (tạo trong repo Day 14 để dựng task & chạy PointPillars)

```text
s04f05
s04f15
s04f25
s04f35
s04f45
s04f55
```

### Lệnh dựng task CVAT 3D & nạp pre-label cho `L4`

```sh
# 1. Tại thư mục repo Day 14:
python scripts/vf_cvat.py prelabel --student DAY24-NhomABCDE-L4 --task A --data "DUONG_DAN_DATA_VF" --frames frames_L4.txt --host http://localhost:8080 --user TEN_DANG_NHAP
python scripts/pp_prelabel.py --data "DUONG_DAN_DATA_VF" --frames frames_L4.txt --out local/pp_L4.json

# 2. Chép local/pp_L4.json sang repo Day 24 rồi chạy:
python scripts/prelabel.py to-csv local/pp_L4.json --out local/pre_L4.csv
python scripts/prelabel.py push local/pre_L4.csv --host http://localhost:8080 --user TEN_DANG_NHAP --task <TASK_ID_L4>
python scripts/export_snapshot.py --host http://localhost:8080 --user TEN_DANG_NHAP --task <TASK_ID_L4> --out ket-qua/snapshots/r0_L4.csv
```
