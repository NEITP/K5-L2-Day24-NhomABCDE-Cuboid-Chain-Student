# Phân công nhiệm vụ · Đinh Quốc Tiến (LEAD · Điều phối & Hồ sơ)

- **Thành viên:** Đinh Quốc Tiến (`2A202603028`) · Bí danh dùng trong lịch/audit: `Tien`
- **Branch làm việc:** `feat/hoso-tien`
- **Vai phụ trách cả buổi:** **LEAD · Điều phối dây chuyền, quản lý hồ sơ, lịch chuyền & tổng hợp nộp bài**
- **Phần việc gán nhãn:**
  - Tác giả (**T**): **L1** (6 frame đầu tiên · CVAT task đặt trên máy Tiến)
  - Vòng 1: kiểm **L5** (`K1`, trên máy Khoa) · kiểm **L4** (`K2`, trên máy Phong)
  - Vòng 2: kiểm **L4** (`K1`, trên máy Phong) · kiểm **L5** (`K2`, trên máy Khoa)

---

## 1. Tệp thuộc quyền quản lý trên branch `feat/hoso-tien`

- `ket-qua/TEAM.md` (đã điền sẵn khung nhóm 5 người — chỉ cần bổ sung mã nhóm, lớp và mục tiêu cá nhân)
- `ket-qua/session.md` (điền mã nhóm, SEED, `SHA256` danh sách frame, task ID `L1–L5`)
- `ket-qua/schedule.csv` và `ket-qua/schedule_r2.csv` (sinh tự động bằng `scripts/session.py`)
- `ket-qua/snapshots/r0_L1.csv`, `r1_L1_{T,K1,K2}.csv`, `r2_L1_{T,K1,K2}.csv` (7 snapshot phần việc L1)
- `ket-qua/gold_report.md` (điền số từ bảng Gold Coach chiếu ở T8 + 3 nhận xét có số)
- `ket-qua/present.pdf` (ghép đủ 5 slide từ cả nhóm — **chỉ bảng/biểu đồ/sơ đồ, KHÔNG chèn ảnh camera/CVAT/BEV**)

---

## 2. Quy trình thực hiện từng chặng (240 phút)

### Trước buổi / 14:00–14:10 · Mở phiên & chia lịch
1. Checkout branch:
   ```sh
   git fetch origin
   git checkout feat/hoso-tien
   ```
2. Kiểm tra môi trường & CVAT local (cài `cvat-sdk` khớp 2 số đầu với server):
   ```sh
   python check_setup.py --cvat-url http://localhost:8080 --cvat-user TEN_DANG_NHAP --data-vf "DUONG_DAN_DATA_VF"
   ```
3. Nhận 30 frame + SEED từ Coach, lưu nguyên thứ tự vào `local/frames.txt` (không commit thư mục `local/`), chạy:
   ```sh
   python scripts/session.py local/frames.txt Tien Vinh Quy Phong Khoa --out ket-qua/schedule.csv
   ```
4. Ghi `SHA256`, mã nhóm, SEED vào `ket-qua/session.md`, hoàn thiện mã nhóm/lớp ở `ket-qua/TEAM.md`, rồi merge sớm `schedule.csv` lên `main` để cả nhóm pull về tách 6 frame.

### T1–T2 (14:10–14:45) · Chốt cấu hình & Pre-label L1
1. Thống nhất chọn **1 file `best_config.json` chung** cho cả 5 người từ Day 14.
2. Tách 6 frame của `L1` từ `schedule.csv` → `frames_L1.txt` ở repo Day 14, tạo task CVAT 3D (nếu chưa có) và chạy PointPillars:
   ```sh
   # Chạy từ thư mục repo Day 14:
   python scripts/vf_cvat.py prelabel --student DAY24-NhomABCDE-L1 --task A --data "DUONG_DAN_DATA_VF" --frames frames_L1.txt --host http://localhost:8080 --user TEN_DANG_NHAP
   python scripts/pp_prelabel.py --data "DUONG_DAN_DATA_VF" --frames frames_L1.txt --out local/pp_L1.json
   ```
3. Chép `pp_L1.json` vào `local/pp_L1.json` của repo Day 24, đẩy vào task trống và xuất `r0_L1.csv`:
   ```sh
   python scripts/prelabel.py to-csv local/pp_L1.json --out local/pre_L1.csv
   python scripts/prelabel.py push local/pre_L1.csv --host http://localhost:8080 --user TEN_DANG_NHAP --task <TASK_ID_L1>
   python scripts/export_snapshot.py --host http://localhost:8080 --user TEN_DANG_NHAP --task <TASK_ID_L1> --out ket-qua/snapshots/r0_L1.csv
   ```

### T3 (14:45–15:30) · Dây chuyền vòng 1 (3 lượt × 15′)
- **Lượt 1 (T · L1):** Sửa pre-label L1 trên máy mình theo `guideline_v0.md` (dạng **Shape**) → xuất `ket-qua/snapshots/r1_L1_T.csv`.
- **Lượt 2 (K1 · L5):** Sang máy **Khoa** kiểm L5, sửa lỗi, gửi dòng lỗi (`round=1, lat=L5, luot=2, nguon_loi=T/PL`) cho **Phong** → xuất `r1_L5_K1.csv` trên máy Khoa.
- **Lượt 3 (K2 · L4):** Sang máy **Phong** kiểm L4 (bắt cả lỗi K1 của Khoa nếu có), gửi dòng lỗi (`round=1, lat=L4, luot=3, nguon_loi=T/K1/PL`) cho **Phong** → xuất `r1_L4_K2.csv` trên máy Phong.
- Cuối vòng 1 (15:30): gom PR 5 branch về `main` và chạy:
  ```sh
  python -m labkit --checkpoint round-1
  ```

### T4–T5 (15:30–16:30) · Điểm yếu & Đổi yêu cầu vòng 2
- Đọc bảng lỗi của mình từ **Phong** (`member_report_v0.md`), tự chốt **1 điểm yếu có số + 1 hành động đo được + mục tiêu vòng 2**.
- Lúc 16:25 nhận Đơn đổi yêu cầu (Đơn A/B) từ Coach, sinh lịch vòng 2 và cập nhật `session.md`:
  ```sh
  python scripts/session.py local/frames.txt Tien Vinh Quy Phong Khoa --round 2 --out ket-qua/schedule_r2.csv
  ```

### T6 (16:30–17:10) · Dây chuyền vòng 2 có cổng QC
- **Bắt buộc chạy `checks.py` trước khi chuyền tay:**
  ```sh
  python ket-qua/checks.py ket-qua/snapshots/r2_L1_T.csv --data-vf "DUONG_DAN_DATA_VF" --out ket-qua/flags.csv
  ```
- **Lượt 1 (T · L1):** Sửa theo `guideline_v1.md`, xử lý hết cờ QC (hoặc ghi lý do giữ lại) → xuất `r2_L1_T.csv`.
- **Lượt 2 (K1 · L4):** Sang máy **Phong** kiểm L4, gửi audit (có cột `co_bi_script_co`) cho Phong → xuất `r2_L4_K1.csv`.
- **Lượt 3 (K2 · L5):** Sang máy **Khoa** kiểm L5, gửi audit cho Phong → xuất `r2_L5_K2.csv`.

### T7–T9 (17:10–18:00) · QC 5, Gold, Trình bày & Nộp bài
1. Merge branch của cả nhóm sau T7, chạy `python -m labkit --checkpoint qc`.
2. Sau khi Coach mở Gold ẩn (T8), cùng **Khoa** điền `ket-qua/gold_report.md` (đủ bảng số + 3 nhận xét có số).
3. Phụ trách nội dung **Slide 2 (Dây chuyền & phân vai)** và ghép đủ **5 slide** thành `ket-qua/present.pdf` (không chèn ảnh camera/CVAT/BEV).
4. Làm **Exit Ticket** cá nhân (3 câu ở mục 12 `docs/lab-day24.html`).
5. Chạy kiểm tra cuối và soát file sạch trước khi push `main` & nộp link fork lên LMS trước **23:59 (UTC+7)**:
   ```sh
   python -m labkit --checkpoint submit
   git add -- ket-qua/
   git diff --cached --name-only
   ```
   *(Kiểm tra chắc chắn KHÔNG có file `.bin`, `.pcd`, ảnh camera, `ket-qua/bev/`, hay dữ liệu Gold trong danh sách commit.)*

---

## 3. Gói 6 frame được chia từ `Data-VF.zip` (phần việc `L1` · `sequence_01`)

> `SHA256` danh sách 30 frame toàn nhóm: `8ded3676e855b847001545205b205eb5ab9c10e0bdc6a369200ee16f19e12e29`
> *(Lưu ý: `Data-VF.zip` có đặt mật khẩu giải nén của Coach; giải nén xong vào `data/Data-VF` trước khi chạy lệnh.)*

| Mã frame | Tệp LiDAR `.bin` tương ứng |
| :---: | --- |
| `s01f05` | `sequence_01/lidar/1616442586799.bin` |
| `s01f15` | `sequence_01/lidar/1616442596800.bin` |
| `s01f25` | `sequence_01/lidar/1616442606800.bin` |
| `s01f35` | `sequence_01/lidar/1616442616800.bin` |
| `s01f45` | `sequence_01/lidar/1616442626800.bin` |
| `s01f55` | `sequence_01/lidar/1616442636800.bin` |

### Nội dung file `frames_L1.txt` (tạo trong repo Day 14 để dựng task & chạy PointPillars)

```text
s01f05
s01f15
s01f25
s01f35
s01f45
s01f55
```

### Lệnh dựng task CVAT 3D & nạp pre-label cho `L1`

```sh
# 1. Tại thư mục repo Day 14:
python scripts/vf_cvat.py prelabel --student DAY24-NhomABCDE-L1 --task A --data "DUONG_DAN_DATA_VF" --frames frames_L1.txt --host http://localhost:8080 --user TEN_DANG_NHAP
python scripts/pp_prelabel.py --data "DUONG_DAN_DATA_VF" --frames frames_L1.txt --out local/pp_L1.json

# 2. Chép local/pp_L1.json sang repo Day 24 rồi chạy:
python scripts/prelabel.py to-csv local/pp_L1.json --out local/pre_L1.csv
python scripts/prelabel.py push local/pre_L1.csv --host http://localhost:8080 --user TEN_DANG_NHAP --task <TASK_ID_L1>
python scripts/export_snapshot.py --host http://localhost:8080 --user TEN_DANG_NHAP --task <TASK_ID_L1> --out ket-qua/snapshots/r0_L1.csv
```

---

## 4. Hướng dẫn thực chiến & Xử lý lỗi nhanh (đã kiểm chứng trên L1)

### 4.1 Sơ đồ 7 file snapshot trên CÙNG 1 task CVAT (`L1`)

Không tạo nhiều task — chỉ cần **1 task CVAT duy nhất** trên máy tác giả. Sau mỗi lượt sửa, bấm **Save** trên CVAT rồi xuất CSV ngay trước khi chuyền máy:

```text
PointPillars ──► r0_L1.csv        (bản gốc máy gợi ý, TUYỆT ĐỐI không sửa)
                    ├── Vòng 1 (guideline v0): r1_L1_T.csv ─► r1_L1_K1.csv ─► r1_L1_K2.csv
                    └── Vòng 2 (guideline v1 + cổng QC): r2_L1_T.csv ─► r2_L1_K1.csv ─► r2_L1_K2.csv
```

> **Lưu ý về Pre-label:** PointPillars chỉ tạo khung nháp để tiết kiệm công vẽ tay (~70% công), nhưng vẫn nhiều hộp ma (`E6`), nhầm lớp `Car`/`Truck` (`E4`), lơ lửng đáy (`E2`) hoặc ngược đầu (`E1`). Sau khi xuất `r0_L1.csv`, tác giả **bắt buộc phải sửa** trên CVAT (dùng chế độ **Shape**, đối chiếu 7 góc camera + LiDAR) trước khi xuất `r1_L1_T.csv`.

### 4.2 Cấu hình `best_config.json` dùng chung cả nhóm

Lưu nội dung sau thành `best_config.json` trong repo Day 14 rồi truyền `--config best_config.json` khi chạy `pp_prelabel.py`:

```json
{
  "voxel_size": 0.16,
  "intensity_mode": "clip",
  "intensity_scale": 1.0,
  "ground_mode": "fixed",
  "delta_z": 0.0,
  "passes": 4,
  "score_thr": 0.5,
  "thr_car": null,
  "thr_cyc": null,
  "thr_ped": null,
  "nms_thr": 0.01,
  "nms_pre": 100,
  "max_num": 50,
  "range_m": 50.0,
  "min_points": 0,
  "merge_nms_thr": 0.1,
  "size_pad_m": 0.1,
  "truck_l_min": 5.6,
  "truck_h_min": 2.4,
  "bus_l_min": 9.0,
  "bus_h_min": 2.8,
  "extra": {}
}
```

### 4.3 Khắc phục nhanh các lỗi hay gặp trên Windows

1. **CVAT local cũ hơn 2.83 (VD `2.81.0`):** Nâng lên `v2.83.0` trong thư mục CVAT và cài SDK khớp nhánh:
   ```powershell
   $env:CVAT_VERSION = "v2.83.0"
   docker compose pull cvat_server cvat_ui
   docker compose up -d
   python -m pip install -r requirements.txt "cvat-sdk==2.83.0"
   ```
2. **Lỗi `HTTP 500` khi tạo task sau khi nâng CVAT `2.81 → 2.83`** (`column "iou_threshold" is of type double precision`): chạy 1 lệnh chuyển kiểu cột đúng theo migration 0015 của CVAT:
   ```powershell
   docker exec cvat_db psql -U root -d cvat -v ON_ERROR_STOP=1 -c "BEGIN; ALTER TABLE quality_control_qualityrequirement ALTER COLUMN iou_threshold TYPE text USING iou_threshold::text; ALTER TABLE quality_control_qualityrequirement ALTER COLUMN iou_threshold TYPE jsonb USING iou_threshold::jsonb; COMMIT;"
   ```
3. **Lỗi `WinError 4551` (Windows chặn `torch_python.dll`) khi chạy `pp_prelabel.py`:** Dùng `Dockerfile` có sẵn trong repo Day 14 để chạy PointPillars trong Docker container.
4. **Quy định bảo mật Public repo:** Giải nén `Data-VF.zip` (hỏi Coach/LEAD mật khẩu) vào `data/Data-VF`. **Tuyệt đối không commit** `data/`, `local/`, `ket-qua/bev/`, file `.bin`/`.pcd`, ảnh camera/CVAT, mật khẩu hay dữ liệu Gold.

### 4.4 Checklist tự soát trước khi mở PR về `main`

- [ ] `ket-qua/TEAM.md` (đủ thông tin 5 người & ghi nhận cá nhân)
- [ ] `ket-qua/session.md` (SHA256, Task ID L1–L5, số hộp r0, Đơn A/B, mốc commit v1)
- [ ] `ket-qua/schedule.csv` và `ket-qua/schedule_r2.csv`
- [ ] `ket-qua/snapshots/`: đủ 7 file `r0_L1.csv`, `r1_L1_{T,K1,K2}.csv`, `r2_L1_{T,K1,K2}.csv`
- [ ] `ket-qua/gold_report.md` (bảng Gold + 3 nhận xét có số)
- [ ] `ket-qua/present.pdf` (đủ 5 slide, chỉ bảng/biểu đồ/sơ đồ, KHÔNG ảnh camera/CVAT/BEV)
- [ ] Chạy `python -m labkit --checkpoint submit` trên `main` sau khi merge đủ 5 nhánh
- [ ] Soát file trước khi commit: `git add -- ket-qua/ phan-cong/ && git diff --cached --name-only`
- [ ] Hoàn thành **Exit Ticket** cá nhân (3 câu trắc nghiệm ở mục 12 `docs/lab-day24.html`)
