# Phân công nhiệm vụ · Nguyễn Công Quý (Guideline owner & CR)

- **Thành viên:** Nguyễn Công Quý (`2A20263149`) · Bí danh dùng trong lịch/audit: `Quy`
- **Branch làm việc:** `feat/guideline-quy`
- **Vai phụ trách cả buổi:** **Guideline owner · Quản lý Guideline v0 → v1, mã lỗi, đề xuất đổi quy tắc (`cr_form.csv`)**
- **Phần việc gán nhãn:**
  - Tác giả (**T**): **L3** (6 frame thứ ba · CVAT task đặt trên máy Quý)
  - Vòng 1: kiểm **L2** (`K1`, trên máy Vinh) · kiểm **L1** (`K2`, trên máy Tiến)
  - Vòng 2: kiểm **L1** (`K1`, trên máy Tiến) · kiểm **L2** (`K2`, trên máy Vinh)

---

## 1. Tệp thuộc quyền quản lý trên branch `feat/guideline-quy`

- `ket-qua/guideline_v0.md` (**tối đa 1 trang**, 5 lớp VF cố định, **≥ 5 Rule ID đo được** dạng `[R-ABCDE-01]`, chốt mã lỗi `E1–E8`)
- `ket-qua/cr_form.csv` (**≥ 3 đề xuất đổi quy tắc** theo khuôn chuẩn, trình Coach duyệt ở T5)
- `ket-qua/guideline_v1.md` (chỉ áp dụng đề xuất có `trang_thai = da_duyet`, kèm Changelog gắn mã `de_xuat_id` + cập nhật Đơn đổi yêu cầu A/B từ Coach)
- `ket-qua/snapshots/r0_L3.csv`, `r1_L3_{T,K1,K2}.csv`, `r2_L3_{T,K1,K2}.csv` (7 snapshot phần việc L3)

---

## 2. Quy trình thực hiện từng chặng

### Trước buổi & T1–T2 (14:00–14:45)
1. Checkout branch:
   ```sh
   git fetch origin
   git checkout feat/guideline-quy
   ```
2. Kiểm tra môi trường & CVAT local:
   ```sh
   python check_setup.py --cvat-url http://localhost:8080 --cvat-user TEN_DANG_NHAP --data-vf "DUONG_DAN_DATA_VF"
   ```
3. **T1 (14:10–14:30 · Trọng tâm 10đ Rubric):** Rà và chốt `ket-qua/guideline_v0.md` cùng cả nhóm trong 20 phút. Kiểm tra bắt buộc:
   - Độ dài **≤ 1 trang** (súc tích, dễ tra nhanh khi gán nhãn).
   - Có **≥ 5 Rule ID đo được** (có con số cụ thể như `≤ 0,3 m`, `±15%`, `≥ 5 điểm`, không viết chung chung kiểu "vẽ cho đẹp").
   - Chốt bảng mã lỗi `E1–E8` (thêm tối đa `E9, E10` nếu cần).
   - Gán thử 2 frame pre-label tạm để phát hiện sớm ca mơ hồ.
4. **T2 (14:30–14:45):** Tách 6 frame của **L3** từ `schedule.csv`, tạo task CVAT 3D trên máy mình, chạy PointPillars bằng `best_config.json` chung, đẩy pre-label và xuất `ket-qua/snapshots/r0_L3.csv`.

### T3 (14:45–15:30) · Dây chuyền vòng 1
- **Lượt 1 (T · L3):** Sửa pre-label L3 theo `guideline_v0.md` (chế độ **Shape**) → xuất `ket-qua/snapshots/r1_L3_T.csv`.
- **Lượt 2 (K1 · L2):** Sang máy **Vinh** kiểm L2, ghi và gửi các dòng lỗi (`round=1, lat=L2, luot=2, nguon_loi=T/PL`) cho **Phong** → xuất `r1_L2_K1.csv` trên máy Vinh.
- **Lượt 3 (K2 · L1):** Sang máy **Tiến** kiểm L1 (bắt cả lỗi K1 của Vinh nếu có), gửi dòng lỗi (`round=1, lat=L1, luot=3, nguon_loi=T/K1/PL`) cho **Phong** → xuất `r1_L1_K2.csv` trên máy Tiến.

### T4–T5 (15:30–16:30) · Hỗ trợ script & Duyệt đổi quy tắc
1. **Hỗ trợ T4:** Gửi cho **Vinh** 1 hàm `rule_*` bám sát Rule ID (ví dụ `rule_ground_ghost` hoặc luật kiểm tra ngưỡng kích thước theo guideline) để tích hợp vào `ket-qua/checks.py`.
2. **T5 (16:05–16:25):**
   - Đọc báo cáo điểm yếu vòng 1 từ **Phong** (`member_report_v0.md`) để thấy nhóm lặp lỗi nào nhiều nhất, đồng thời tự chốt **1 điểm yếu + 1 hành động + mục tiêu vòng 2** cho bản thân.
   - Lập **≥ 3 đề xuất đổi quy tắc** (`ĐX-01`, `ĐX-02`, `ĐX-03`…) trong `ket-qua/cr_form.csv`. Cột `de_nghi` viết đúng khuôn:
     > `"Khi <kịch bản>, thì <lớp / thuộc tính / hình học> phải <hành vi>, đạt <tiêu chí đo được>"`
   - Trình Coach duyệt (cần ≥ 1 đề xuất đạt `da_duyet`). Ghi rõ `trang_thai` (`da_duyet` / `cho_duyet` / `tu_choi`) và `nguoi_duyet`.
3. **16:25–16:30 (Đơn đổi yêu cầu từ Coach):**
   - Nhận Đơn A (30 m, siết ±5% / ±10%) hoặc Đơn B (tách Cyclist) → ghi thêm mã ĐX tương ứng vào `cr_form.csv`.
   - Cập nhật `ket-qua/guideline_v1.md` với **Changelog gắn mã ĐX** cho từng thay đổi.
   - **Cấm đổi quy tắc bằng miệng** (trừ −5đ nếu thay đổi ngoài quy trình!). Các đề xuất `cho_duyet` **không** áp dụng ở vòng 2.

### T6 (16:30–17:10) · Dây chuyền vòng 2 có cổng QC
- Chạy `checks.py` trước mỗi lần chuyền tay!
- **Lượt 1 (T · L3):** Sửa theo `guideline_v1.md` + qua cổng QC → xuất `r2_L3_T.csv`.
- **Lượt 2 (K1 · L1):** Sang máy **Tiến** kiểm L1, gửi audit (có cột `co_bi_script_co`) cho Phong → xuất `r2_L1_K1.csv`.
- **Lượt 3 (K2 · L2):** Sang máy **Vinh** kiểm L2, gửi audit cho Phong → xuất `r2_L2_K2.csv`.

### T7–T9 (17:10–18:00)
- Phối hợp với **Khoa** xử lý các ca mơ hồ (`ambiguous_pending=yes` nếu liên quan đề xuất `cho_duyet`) trong QC 5 và chuẩn bị **Slide 5 (Quyết định QC 5 & 1 bài học từ Gold)** gửi **Tiến** ghép `present.pdf`.
- Làm **Exit Ticket** cá nhân (3 câu).
- Push branch `feat/guideline-quy` và mở PR về `main`.

---

## 3. Gói 6 frame được chia từ `Data-VF.zip` (phần việc `L3` · `sequence_03`)

> `SHA256` danh sách 30 frame toàn nhóm: `8ded3676e855b847001545205b205eb5ab9c10e0bdc6a369200ee16f19e12e29`
> *(Lưu ý: `Data-VF.zip` có đặt mật khẩu giải nén của Coach; giải nén xong vào `data/Data-VF` trước khi chạy lệnh.)*

| Mã frame | Tệp LiDAR `.bin` tương ứng |
| :---: | --- |
| `s03f05` | `sequence_03/lidar/1616618327499.bin` |
| `s03f15` | `sequence_03/lidar/1616618337500.bin` |
| `s03f25` | `sequence_03/lidar/1616618348500.bin` |
| `s03f35` | `sequence_03/lidar/1616618358500.bin` |
| `s03f45` | `sequence_03/lidar/1616618368500.bin` |
| `s03f55` | `sequence_03/lidar/1616618378499.bin` |

### Nội dung file `frames_L3.txt` (tạo trong repo Day 14 để dựng task & chạy PointPillars)

```text
s03f05
s03f15
s03f25
s03f35
s03f45
s03f55
```

### Lệnh dựng task CVAT 3D & nạp pre-label cho `L3`

```sh
# 1. Tại thư mục repo Day 14:
python scripts/vf_cvat.py prelabel --student DAY24-NhomABCDE-L3 --task A --data "DUONG_DAN_DATA_VF" --frames frames_L3.txt --host http://localhost:8080 --user TEN_DANG_NHAP
python scripts/pp_prelabel.py --data "DUONG_DAN_DATA_VF" --frames frames_L3.txt --out local/pp_L3.json

# 2. Chép local/pp_L3.json sang repo Day 24 rồi chạy:
python scripts/prelabel.py to-csv local/pp_L3.json --out local/pre_L3.csv
python scripts/prelabel.py push local/pre_L3.csv --host http://localhost:8080 --user TEN_DANG_NHAP --task <TASK_ID_L3>
python scripts/export_snapshot.py --host http://localhost:8080 --user TEN_DANG_NHAP --task <TASK_ID_L3> --out ket-qua/snapshots/r0_L3.csv
```

---

## 4. Hướng dẫn thực chiến & Xử lý lỗi nhanh (đã kiểm chứng trên L1)

### 4.1 Sơ đồ 7 file snapshot trên CÙNG 1 task CVAT (`L3`)

Không tạo nhiều task — chỉ cần **1 task CVAT duy nhất** trên máy tác giả. Sau mỗi lượt sửa, bấm **Save** trên CVAT rồi xuất CSV ngay trước khi chuyền máy:

```text
PointPillars ──► r0_L3.csv        (bản gốc máy gợi ý, TUYỆT ĐỐI không sửa)
                    ├── Vòng 1 (guideline v0): r1_L3_T.csv ─► r1_L3_K1.csv ─► r1_L3_K2.csv
                    └── Vòng 2 (guideline v1 + cổng QC): r2_L3_T.csv ─► r2_L3_K1.csv ─► r2_L3_K2.csv
```

> **Lưu ý về Pre-label:** PointPillars chỉ tạo khung nháp để tiết kiệm công vẽ tay (~70% công), nhưng vẫn nhiều hộp ma (`E6`), nhầm lớp `Car`/`Truck` (`E4`), lơ lửng đáy (`E2`) hoặc ngược đầu (`E1`). Sau khi xuất `r0_L3.csv`, tác giả **bắt buộc phải sửa** trên CVAT (dùng chế độ **Shape**, đối chiếu 7 góc camera + LiDAR) trước khi xuất `r1_L3_T.csv`.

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

- [x] `ket-qua/guideline_v0.md` (≤ 1 trang, ≥ 5 Rule ID đo được, chốt mã lỗi E1–E8) — *đã hoàn thành: 1 trang A4, 6 Rule ID `[R-ABCDE-01]`–`[R-ABCDE-06]`, đủ bảng `E1–E8`*
- [x] `ket-qua/cr_form.csv` (≥ 3 đề xuất đúng khuôn, có trạng thái duyệt của Coach) — *đã hoàn thành: 4 đề xuất `ĐX-01..04` (`3 da_duyet`, `1 cho_duyet`), 4/4 đúng khuôn*
- [x] `ket-qua/guideline_v1.md` (chỉ áp dụng đề xuất `da_duyet` + Đơn A/B, có Changelog gắn mã ĐX) — *đã hoàn thành: áp `ĐX-01/02/04` + Đơn A (`≤ 30 m`, `±5%/±10%`), tách riêng `ĐX-03 cho_duyet`*
- [x] `ket-qua/snapshots/`: đủ 7 file `r0_L3.csv`, `r1_L3_{T,K1,K2}.csv`, `r2_L3_{T,K1,K2}.csv` — *đủ 7 file, `r0_L3` nguyên vẹn, `r2_L3_K2` chuẩn Đơn A (`49` hộp `≤ 30 m`), kèm hồ sơ QC/QA `L3` (`flags_L3_*.csv`, `audit_L3_r{1,2}.csv`, `qc5_L3_{sample,frames}.csv`, `l3_qc_qa_signoff.md` — Đạt chuẩn `Release`)*
- [x] Phối hợp Khoa làm Slide 5 & gửi Tiến — *đã soạn xong bảng số liệu không ảnh, `prelabel.py cost`, báo cáo `≤ 30 m` và gói bàn giao tại `local/handoff_quy/`*
- [ ] Soát file trước khi commit: `git add -- ket-qua/ phan-cong/ && git diff --cached --name-only` *(sẵn sàng tự kiểm tra & push `feat/guideline-quy` theo `local/handoff_quy/README_QUY.md`)*
- [ ] Hoàn thành **Exit Ticket** cá nhân (3 câu trắc nghiệm ở mục 12 `docs/lab-day24.html`) *(đã chuẩn bị đáp án xác minh tại `local/handoff_quy/slide5_and_exit_ticket.md`)*
