# Phân công nhiệm vụ · Trần Đình Quang Vinh (Script lead · Cổng QC)

- **Thành viên:** Trần Đình Quang Vinh (`2A202603041`) · Bí danh dùng trong lịch/audit: `Vinh`
- **Branch làm việc:** `feat/script-vinh`
- **Vai phụ trách cả buổi:** **Script lead · Xây dựng `checks.py`, đo recall/precision, vận hành Cổng QC**
- **Phần việc gán nhãn:**
  - Tác giả (**T**): **L2** (6 frame thứ hai · CVAT task đặt trên máy Vinh)
  - Vòng 1: kiểm **L1** (`K1`, trên máy Tiến) · kiểm **L5** (`K2`, trên máy Khoa)
  - Vòng 2: kiểm **L5** (`K1`, trên máy Khoa) · kiểm **L1** (`K2`, trên máy Tiến)

---

## 1. Tệp thuộc quyền quản lý trên branch `feat/script-vinh`

- `ket-qua/checks.py` (đã copy sẵn khung từ `scripts/checks_starter.py`, cần bổ sung **≥ 3 hàm `rule_*`** để đạt **≥ 6 luật**)
- `ket-qua/script_report.md` (báo cáo recall/precision có tử số & mẫu số vòng 1 & vòng 2, ví dụ cờ đúng/nhầm, phân tích từng luật)
- `ket-qua/snapshots/r0_L2.csv`, `r1_L2_{T,K1,K2}.csv`, `r2_L2_{T,K1,K2}.csv` (7 snapshot phần việc L2)
- File phụ trợ đánh giá (có thể lưu để đối chiếu): `ket-qua/script_eval_r1.json`, `ket-qua/script_eval_r2.json`, `ket-qua/flags_eval_r1.csv`
- **Lưu ý:** Ảnh vẽ từ `bev_viz.py` đặt trong `ket-qua/bev/` để xem nội bộ, **TUYỆT ĐỐI KHÔNG commit** lên fork Public.

---

## 2. Quy trình thực hiện từng chặng

### Trước buổi & T1–T2 (14:00–14:45)
1. Checkout branch:
   ```sh
   git fetch origin
   git checkout feat/script-vinh
   ```
2. Kiểm tra setup & cài thêm `matplotlib` (để chạy `bev_viz.py`):
   ```sh
   python check_setup.py --cvat-url http://localhost:8080 --cvat-user TEN_DANG_NHAP --data-vf "DUONG_DAN_DATA_VF"
   ```
3. Lấy 6 frame của **L2** từ `ket-qua/schedule.csv`, tạo task CVAT 3D trên máy mình, chạy PointPillars (repo Day 14) bằng `best_config.json` chung, đẩy pre-label và xuất `ket-qua/snapshots/r0_L2.csv`.

### T3 (14:45–15:30) · Dây chuyền vòng 1
- **Lượt 1 (T · L2):** Sửa pre-label L2 theo `guideline_v0.md` (chế độ **Shape**) → xuất `ket-qua/snapshots/r1_L2_T.csv`.
- **Lượt 2 (K1 · L1):** Sang máy **Tiến** kiểm L1, gửi các dòng lỗi (`round=1, lat=L1, luot=2, nguon_loi=T/PL`) cho **Phong** → xuất `r1_L1_K1.csv` trên máy Tiến.
- **Lượt 3 (K2 · L5):** Sang máy **Khoa** kiểm L5 (bắt cả lỗi K1 của Tiến nếu có), gửi dòng lỗi (`round=1, lat=L5, luot=3, nguon_loi=T/K1/PL`) cho **Phong** → xuất `r1_L5_K2.csv` trên máy Khoa.

### T4 (15:30–16:05) · Sprint script (trọng tâm của Vinh — 15 điểm Rubric)
1. Mở `ket-qua/checks.py` (đã có 3 luật mẫu `rule_day` → `E2`, `rule_size` → `E3`, `rule_pts` → `E6`).
2. Phối hợp với **Quý** và **Phong** viết thêm **≥ 3 hàm `rule_*`** (mỗi hàm nhận `(box, ctx)` và trả về list mã lỗi, ví dụ `["E6"]`). Gợi ý các luật hiệu quả cao:
   - `rule_overlap(box, ctx)` → `["E6"]`: phát hiện 2 hộp chồng lấn bất thường (BEV-IoU > 0.30, hộp trùng/hộp ma).
   - `rule_ground_ghost(box, ctx)` → `["E6"]`: tỷ lệ điểm nằm sát mặt đất quá cao (ví dụ > 85% điểm trong hộp có `z <= ground + 0.15 m`) → hộp ma ôm mặt đường.
   - `rule_yaw_align(box, ctx)` → `["E1"]`: kiểm tra hướng `yaw` lệch mạnh so với trục chính (PCA) của cụm điểm trong hộp (đặc biệt với `Car`/`Truck`/`Bus` có đủ điểm).
   - `rule_center_shift(box, ctx)` → `["E7"]`: tâm hình học của hộp lệch quá xa (ví dụ > 0.45 m trên mặt phẳng XY) so với trung vị cụm điểm phía trên mặt đất bên trong hộp.
3. Chạy đánh giá trên **toàn bộ snapshot trước khi sửa** của vòng 1 (`_T.csv` và `_K1.csv`, **không** đo trên `_K2.csv`):
   ```sh
   python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule.csv --data-vf "DUONG_DAN_DATA_VF" --round 1 --flags-out ket-qua/flags_eval_r1.csv --out ket-qua/script_eval_r1.json
   ```
4. Soi các cờ `khop_audit=0` bằng `bev_viz.py` trước khi kết luận là cờ nhầm:
   ```sh
   python scripts/bev_viz.py ket-qua/flags_eval_r1.csv --snapshot ket-qua/snapshots/r1_L2_T.csv --data-vf "DUONG_DAN_DATA_VF" --checks ket-qua/checks.py --out ket-qua/bev/r1_L2_T
   ```
5. Điền kết quả vòng 1 vào `ket-qua/script_report.md` (bắt buộc ghi **tử số và mẫu số**; nếu mẫu số = 0 thì giữ `null` và giải thích rõ; nếu luật mới chưa gặp ca thật thì tạo ca minh họa và ghi riêng ngoài số đo).

### T5 & Đổi yêu cầu (16:05–16:30)
- Tự chốt **1 điểm yếu + 1 hành động + mục tiêu vòng 2** gửi cho **Phong** (`member_report_v0.md`).
- Khi Coach công bố **Đơn đổi yêu cầu (16:25)**: cập nhật ngay ngưỡng trong `ket-qua/checks.py` (ví dụ Đơn A: phạm vi 30 m & dung sai `size_range` ±5% cho `Car/Truck/Bus`, ±10% cho `Pedestrian/Cyclist`) và push lên `main` trước khi cả nhóm chạy vòng 2!

### T6 (16:30–17:10) · Dây chuyền vòng 2 & Cổng QC
- Hỗ trợ cả nhóm chạy cổng QC trước mỗi lần chuyền tay:
  ```sh
  python ket-qua/checks.py ket-qua/snapshots/r2_L2_T.csv --data-vf "DUONG_DAN_DATA_VF" --out ket-qua/flags.csv
  ```
- **Lượt 1 (T · L2):** Sửa theo `guideline_v1.md` + qua cổng QC → xuất `r2_L2_T.csv`.
- **Lượt 2 (K1 · L5):** Sang máy **Khoa** kiểm L5 → xuất `r2_L5_K1.csv`, gửi audit (có cột `co_bi_script_co`) cho Phong.
- **Lượt 3 (K2 · L1):** Sang máy **Tiến** kiểm L1 → xuất `r2_L1_K2.csv`, gửi audit cho Phong.
- Cuối vòng 2, chạy đo lại `script_eval.py` cho vòng 2 và cập nhật `ket-qua/script_report.md`:
  ```sh
  python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r2.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule_r2.csv --data-vf "DUONG_DAN_DATA_VF" --round 2 --flags-out ket-qua/flags_eval_r2.csv --out ket-qua/script_eval_r2.json
  ```

### T7–T9 (17:10–18:00)
- Chuẩn bị số liệu **Slide 4 (Script: luật bắt tốt nhất, recall/precision, phân tích cờ nhầm)** gửi cho **Tiến** ghép vào `present.pdf`.
- Làm **Exit Ticket** cá nhân (3 câu).
- Push branch `feat/script-vinh` và mở PR về `main` (kiểm tra chắc chắn không commit thư mục `ket-qua/bev/`).

---

## 3. Gói 6 frame được chia từ `Data-VF.zip` (phần việc `L2` · `sequence_02`)

> `SHA256` danh sách 30 frame toàn nhóm: `8ded3676e855b847001545205b205eb5ab9c10e0bdc6a369200ee16f19e12e29`
> *(Lưu ý: `Data-VF.zip` có đặt mật khẩu giải nén của Coach; giải nén xong vào `data/Data-VF` trước khi chạy lệnh.)*

| Mã frame | Tệp LiDAR `.bin` tương ứng |
| :---: | --- |
| `s02f05` | `sequence_02/lidar/1616618398500.bin` |
| `s02f15` | `sequence_02/lidar/1616618408499.bin` |
| `s02f25` | `sequence_02/lidar/1616618418500.bin` |
| `s02f35` | `sequence_02/lidar/1616618429001.bin` |
| `s02f45` | `sequence_02/lidar/1616618438999.bin` |
| `s02f55` | `sequence_02/lidar/1616618450000.bin` |

### Nội dung file `frames_L2.txt` (tạo trong repo Day 14 để dựng task & chạy PointPillars)

```text
s02f05
s02f15
s02f25
s02f35
s02f45
s02f55
```

### Lệnh dựng task CVAT 3D & nạp pre-label cho `L2`

```sh
# 1. Tại thư mục repo Day 14:
python scripts/vf_cvat.py prelabel --student DAY24-NhomABCDE-L2 --task A --data "DUONG_DAN_DATA_VF" --frames frames_L2.txt --host http://localhost:8080 --user TEN_DANG_NHAP
python scripts/pp_prelabel.py --data "DUONG_DAN_DATA_VF" --frames frames_L2.txt --out local/pp_L2.json

# 2. Chép local/pp_L2.json sang repo Day 24 rồi chạy:
python scripts/prelabel.py to-csv local/pp_L2.json --out local/pre_L2.csv
python scripts/prelabel.py push local/pre_L2.csv --host http://localhost:8080 --user TEN_DANG_NHAP --task <TASK_ID_L2>
python scripts/export_snapshot.py --host http://localhost:8080 --user TEN_DANG_NHAP --task <TASK_ID_L2> --out ket-qua/snapshots/r0_L2.csv
```

---

## 4. Hướng dẫn thực chiến & Xử lý lỗi nhanh (đã kiểm chứng trên L1)

### 4.1 Sơ đồ 7 file snapshot trên CÙNG 1 task CVAT (`L2`)

Không tạo nhiều task — chỉ cần **1 task CVAT duy nhất** trên máy tác giả. Sau mỗi lượt sửa, bấm **Save** trên CVAT rồi xuất CSV ngay trước khi chuyền máy:

```text
PointPillars ──► r0_L2.csv        (bản gốc máy gợi ý, TUYỆT ĐỐI không sửa)
                    ├── Vòng 1 (guideline v0): r1_L2_T.csv ─► r1_L2_K1.csv ─► r1_L2_K2.csv
                    └── Vòng 2 (guideline v1 + cổng QC): r2_L2_T.csv ─► r2_L2_K1.csv ─► r2_L2_K2.csv
```

> **Lưu ý về Pre-label:** PointPillars chỉ tạo khung nháp để tiết kiệm công vẽ tay (~70% công), nhưng vẫn nhiều hộp ma (`E6`), nhầm lớp `Car`/`Truck` (`E4`), lơ lửng đáy (`E2`) hoặc ngược đầu (`E1`). Sau khi xuất `r0_L2.csv`, tác giả **bắt buộc phải sửa** trên CVAT (dùng chế độ **Shape**, đối chiếu 7 góc camera + LiDAR) trước khi xuất `r1_L2_T.csv`.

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

- [ ] `ket-qua/checks.py` (≥ 6 hàm `rule_*`, đã cập nhật ngưỡng Đơn A/B cho vòng 2)
- [ ] `ket-qua/script_report.md` (recall/precision vòng 1 & 2 kèm tử/mẫu, cờ đúng/nhầm, minh họa luật mới)
- [ ] `ket-qua/snapshots/`: đủ 7 file `r0_L2.csv`, `r1_L2_{T,K1,K2}.csv`, `r2_L2_{T,K1,K2}.csv`
- [ ] Gửi nội dung Slide 4 cho Tiến; KHÔNG commit thư mục `ket-qua/bev/`
- [ ] Soát file trước khi commit: `git add -- ket-qua/ phan-cong/ && git diff --cached --name-only`
- [ ] Hoàn thành **Exit Ticket** cá nhân (3 câu trắc nghiệm ở mục 12 `docs/lab-day24.html`)
