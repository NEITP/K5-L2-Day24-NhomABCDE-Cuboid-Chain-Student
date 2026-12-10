# Biên bản xác nhận QC & QA phần việc `L3` · NhomABCDE (Day 24)

- **Phần việc:** `L3` (`sequence_03`: `s03f05`, `s03f15`, `s03f25`, `s03f35`, `s03f45`, `s03f55`)
- **Tác giả (`T`) & Guideline owner:** Nguyễn Công Quý (`2A20263149` · `Quy`)
- **Đội ngũ kiểm tra & xác nhận chéo:**
  - Trần Phạm Hoàng Phong (`2A202603198` · `Phong`) — `K1` vòng 1, `K2` vòng 2, Audit lead
  - Phùng Danh Khoa (`2A202603206` · `Khoa`) — `K2` vòng 1, `K1` vòng 2, QA lead `QC 5`
  - Trần Đình Quang Vinh (`2A202603041` · `Vinh`) — Script lead cổng QC `checks.py` (7 luật)
- **Kết luận nghiệm thu phần việc `L3`:** **Đạt chuẩn `Release`** (`49` hộp `≤ 30,0 m` theo `guideline_v1.md` & Đơn đổi yêu cầu A).

---

## 1. Dây chuyền 2 vòng & Nhật ký kiểm (`L3`)

| Chặng | Lượt & Người phụ trách | Snapshot đầu → cuối | Số hộp | Ghi nhận lỗi & Xử lý (`ket-qua/audit_L3_r1.csv`, `audit_L3_r2.csv`) |
| --- | --- | --- | :---: | --- |
| T2 (Pre-label) | Nguyễn Công Quý (`2A20263149` · `Quy`) | `r0_L3.csv` (bản gốc PointPillars) | `72` | Giữ nguyên `72` hộp pre-label (`55` hộp `≤ 30 m`, `17` hộp `> 30 m`). |
| Vòng 1 · `T` | Nguyễn Công Quý (`2A20263149` · `Quy`) | `r0_L3.csv` → `r1_L3_T.csv` | `72 → 63` | Xóa `26` hộp ma `E6`, thêm `17` vật sót `E5`, sửa `6` ca ngược đầu `E1` và `1` ca sai lớp `E4` theo `guideline_v0.md`. |
| Vòng 1 · `K1` (`luot=2`) | Trần Phạm Hoàng Phong (`2A202603198` · `Phong`) | `r1_L3_T.csv` → `r1_L3_K1.csv` | `63 → 62` | Bắt và sửa `4` lỗi (`audit_L3_r1.csv`): xóa hộp ma mặt đường `s03f35 #3044` (`E6`, `nguon_loi=T`), hạ đáy `s03f05 #3003` và `s03f15 #3023` (`E2`, `T`), bật `occluded=1` cho `s03f55 #3066` (`E8`, `PL`). |
| Vòng 1 · `K2` (`luot=3`) | Phùng Danh Khoa (`2A202603206` · `Khoa`) | `r1_L3_K1.csv` → `r1_L3_K2.csv` | `62 → 62` | Bắt và sửa `2` lỗi sót qua `K1` (`audit_L3_r1.csv`): hạ đáy `s03f05 #3011` (`E2`, `T`), bật `occluded=1` cho `s03f15 #3016` (`E8`, `PL`). Khóa bản v0 (`62` hộp: `49` trong `≤ 30 m`, `13` trong `> 30–50 m`). |
| T5 (CR & Đơn A) | Trần Phạm Hoàng Phong (`Phong`) & Coach | `cr_form.csv` → `guideline_v1.md` | — | Coach duyệt `ĐX-01`, `ĐX-02`, `ĐX-04` (`da_duyet`, gồm Đơn A `≤ 30,0 m`, `±5%/±10%`); giữ `ĐX-03` ở `cho_duyet` (không áp dụng vòng 2). |
| Vòng 2 · `T` | Nguyễn Công Quý (`2A20263149` · `Quy`) | `r1_L3_K2.csv` → `r2_L3_T.csv` | `62 → 49` | Loại `13` hộp `> 30,0 m` (`21,0%`, gồm `Bus s03f55 #3085`), siết `3` hộp `Car` vào dung sai `±5%` (`#3001`, `#3052`, `#3066`), soát Side view và chạy cổng QC trước khi chuyền. |
| Vòng 2 · `K1` (`luot=2`) | Phùng Danh Khoa (`2A202603206` · `Khoa`) | `r2_L3_T.csv` → `r2_L3_K1.csv` | `49 → 49` | Bắt và sửa `1` lỗi (`audit_L3_r2.csv`, `co_bi_script_co=khong`): bật lại `occluded=1` cho `s03f05 #3005` (`E8 nhe`, `T`). |
| Vòng 2 · `K2` (`luot=3`) | Trần Phạm Hoàng Phong (`2A202603198` · `Phong`) | `r2_L3_K1.csv` → `r2_L3_K2.csv` | `49 → 49` | Bắt và sửa `1` lỗi sót qua `K1` (`audit_L3_r2.csv`, `co_bi_script_co=khong`): chỉnh tâm ngang `s03f15 #3021` (`E7 chinh`, lệch `+0,340 m`, `T`). Khóa bản v1 cuối (`49` hộp, `max_r = 28,84 m`). |

---

## 2. Kết quả cổng QC Script 7 luật — Trần Đình Quang Vinh (`2A202603041` · `Vinh`)

Chạy bộ 7 luật từ `ket-qua/checks.py` (`R_DAY`, `R_SIZE`, `R_PTS`, `R_OVERLAP`, `R_GROUND_GHOST`, `R_YAW_ALIGN`, `R_CENTER_SHIFT`) trên các snapshot `L3`:

| Tệp cờ QC | Số hộp | Tổng cờ | `R_DAY` | `R_SIZE` | `R_PTS` | `R_OVERLAP` | `R_GROUND_GHOST` | `R_YAW_ALIGN` | `R_CENTER_SHIFT` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `ket-qua/flags_L3_r0.csv` (`r0_L3`) | `72` | `70` | `21` | `0` | `1` | `0` | `0` | `2` | `46` |
| `ket-qua/flags_L3_r1_T.csv` (`r1_L3_T`) | `63` | `30` | `3` | `0` | `0` | `0` | `0` | `1` | `26` |
| `ket-qua/flags_L3_r1_K2.csv` (`r1_L3_K2`) | `62` | `25` | `0` | `0` | `0` | `0` | `0` | `1` | `24` |
| `ket-qua/flags_L3_r2_K2.csv` (`r2_L3_K2`) | `49` | `17` | **`0`** | **`0`** | **`0`** | **`0`** | **`0`** | **`0`** | `17` |

- **Ghi nhận kỹ thuật cổng QC:**
  - Tại `r1_L3_T`, `R_DAY` bắt đúng `3/3` lỗi đáy `E2` (`s03f05 #3003`, `#3011`; `s03f15 #3023`). Riêng hộp ma mặt đường `s03f35 #3044` có `11` điểm LiDAR (nhỏ hơn ngưỡng `>= 12` điểm đang dùng trong bản `checks.py` vòng 1) nên được Trần Phạm Hoàng Phong (`K1`) phát hiện thủ công và Nguyễn Công Quý đề xuất `ĐX-01` hạ ngưỡng xuống `>= 5` điểm.
  - Tại `r2_L3_K2` (`49` hộp khóa vòng 2), **cả 6 luật hình học/lớp/hộp ma (`R_DAY`, `R_SIZE`, `R_PTS`, `R_OVERLAP`, `R_GROUND_GHOST`, `R_YAW_ALIGN`) đều đạt `0` cờ**. Toàn bộ `17` cờ `R_CENTER_SHIFT` còn lại (`#3001`, `#3002`, `#3003`, `#3006`, `#3007`, `#3013`, `#3015`, `#3017`, `#3076`, `#3033`, `#3039`, `#3049`, `#3050`, `#3051`, `#3061`, `#3063`, `#3064`) đều rơi vào xe con không che khuất và **được giữ lại có lý do**: tia LiDAR chỉ phản xạ trên bề mặt gần của thân xe khiến trung vị cụm điểm lệch khỏi tâm hình học cuboid, trong khi kiểm tra trực quan đa camera xác nhận khung hộp ôm sát toàn bộ thân xe.

---

## 3. Chỉ số cải thiện cá nhân (`T5 → T6`) — Trần Phạm Hoàng Phong (`2A202603198` · `Phong`)

- **Điểm yếu vòng 1 (`Quy`, phần việc `L3`):** Lỗi sai đáy `E2` (`3` lỗi trên `63` hộp tại `r1_L3_T` = **`0,476` lỗi `E2` / 10 hộp**, chiếm `50%` tổng số `6` lỗi vòng 1 của `L3`).
- **Hành động đo được ở vòng 2:** Kiểm tra góc nhìn Side đối chiếu vòng điểm mặt đường bán kính `4 m` (mục tiêu `|z - h/2 - ground_z| ≤ 0,20 m` theo `ĐX-02`) và chạy cổng QC `checks.py` trước mọi lần lưu/chuyền tay.
- **Mục tiêu & Kết quả đo trên cùng định nghĩa (`lỗi E2 / 10 hộp`):**
  - Vòng 1 (`r1_L3_T`): **`0,476`** (`3 / 63 × 10`) · Mục tiêu vòng 2: **`0,100`** · Thực đạt vòng 2 (`r2_L3_T`): **`0,000`** (`0 / 49 × 10`, độ lệch đáy lớn nhất `0,0101 m`).
  - **Tỷ lệ đạt mục tiêu:** `clamp((0,000 - 0,476) / (0,100 - 0,476), 0, 1) = 1,000` (**`100%`**). Tổng lỗi trên 10 hộp của `L3` giảm từ `0,952` (`6/63`) xuống `0,408` (`2/49`), tương đương giảm **`57,1%`**.

---

## 4. Nghiệm thu QA `QC 5` & Hiệu quả Pre-label — Phùng Danh Khoa (`2A202603206` · `Khoa`)

- **Mẫu cuboid (`ket-qua/qc5_L3_sample.csv`):** Bốc phân tầng (`seed=2403`) **`12` hộp duy nhất** trên đủ `6` frame `L3` (`2` hộp/frame: `7 Car`, `3 Cyclist`, `1 Truck`, `1 Pedestrian`; vượt hạn ngạch `≥ 10` hộp/phần việc). Kết quả: **`0` lỗi nặng, `0` lỗi chính, `0` ca `ambiguous_pending=yes`** (các hộp đều nằm trong `≤ 30,0 m`, sai số kích thước đạt `±5%` / `±10%`, đáy sát mặt đường, hướng khớp camera).
- **Quét `E5` theo frame (`ket-qua/qc5_L3_frames.csv`):** Quét độc lập `2` frame (`s03f25`, `s03f35`; vượt hạn ngạch `≥ 1` frame/phần việc) trên đủ 7 góc camera và LiDAR trong `≤ 30,0 m` → **`0` vật thể bỏ sót (`dat_khong_e5`)**.
- **Chi phí sửa Pre-label (`scripts/prelabel.py cost`):**
  - `r0_L3` (`72` hộp) → `r1_L3_K2` (`62` hộp, `≤ 50 m`): `kept=27`, `edited=17`, `deleted=28`, `added=18`, `chi_phi_sua = 34,9` so với `62` vẽ từ đầu → tiết kiệm **`43,7%`** (`tiet_kiem = 0,437`).
  - `r0_L3` (`72` hộp) → `r2_L3_K2` (`49` hộp, Đơn A `≤ 30 m`): `kept=19`, `edited=14`, `deleted=39`, `added=16`, `chi_phi_sua = 34,7` so với `49` vẽ từ đầu → tiết kiệm **`29,2%`** (`tiet_kiem = 0,292`; tỷ lệ giảm do phải xóa thêm `13` hộp hợp lệ nằm ngoài vòng `30,0 m`).
- **Xác nhận bàn giao:** Phần việc `L3` (`ket-qua/snapshots/r2_L3_K2.csv`, `49` hộp) đủ điều kiện **Đạt chuẩn `Release`** để ghép vào lô nghiệm thu toàn nhóm `NhomABCDE`.
