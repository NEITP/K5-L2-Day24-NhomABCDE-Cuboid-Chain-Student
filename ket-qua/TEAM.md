# TEAM · Day 24

- Mã nhóm: NhomABCDE
- Lớp: K5-L2

Dùng bí danh thống nhất trong toàn bộ lịch chuyền và nhật ký kiểm (`Tien`, `Vinh`, `Quy`, `Phong`, `Khoa`). T là tác giả, K1 và K2 là hai người kiểm khác nhau.

## Danh sách thành viên

| STT | Bí danh | Họ và tên | Mã học viên | Branch | Vai phụ trách |
| :---: | --- | --- | --- | --- | --- |
| 1 | `Tien` | Đinh Quốc Tiến | `2A202603028` | `feat/hoso-tien` | LEAD · Điều phối & Hồ sơ |
| 2 | `Vinh` | Trần Đình Quang Vinh | `2A202603041` | `feat/script-vinh` | Script lead · Cổng QC |
| 3 | `Quy` | Nguyễn Công Quý | `2A20263149` | `feat/guideline-quy` | Guideline owner & CR |
| 4 | `Phong` | Trần Phạm Hoàng Phong | `2A202603198` | `feat/audit-phong` | Audit lead · Báo cáo điểm yếu |
| 5 | `Khoa` | Phùng Danh Khoa | `2A202603206` | `feat/qa-khoa` | QA lead · Nghiệm thu QC 5 |

## Lịch chuyền tay (5 phần việc · 30 frame)

| Phần việc | T | K1 vòng 1 | K2 vòng 1 | K1 vòng 2 | K2 vòng 2 |
| --- | --- | --- | --- | --- | --- |
| L1 | Tien | Vinh | Quy | Quy | Vinh |
| L2 | Vinh | Quy | Phong | Phong | Quy |
| L3 | Quy | Phong | Khoa | Khoa | Phong |
| L4 | Phong | Khoa | Tien | Tien | Khoa |
| L5 | Khoa | Tien | Vinh | Vinh | Tien |

## Bảng trách nhiệm chính

| Trách nhiệm | Thành viên |
| --- | --- |
| Điều phối, lịch chuyền, hồ sơ & nộp bài (LEAD) | Đinh Quốc Tiến (`Tien`) |
| Guideline và mã lỗi (`guideline_v0/v1`, `cr_form.csv`) | Nguyễn Công Quý (`Quy`) |
| Gom audit và báo cáo điểm yếu (`audit_log`, `member_report`) | Trần Phạm Hoàng Phong (`Phong`) |
| Sprint script và cổng QC (`checks.py`, `script_report.md`) | Trần Đình Quang Vinh (`Vinh`) |
| Nghiệm thu QC 5 và đo chi phí pre-label (`qc5`, `decision.md`) | Phùng Danh Khoa (`Khoa`) |

## Ghi nhận cá nhân & mục tiêu cải thiện vòng 2

- **Tien (`L1`):** Dựng lịch 30 frame (`schedule.csv`, `schedule_r2.csv`), chốt cấu hình `best_config.json`, nâng cấp CVAT `v2.83.0`, hoàn thiện đủ 7 snapshot `L1` (`r0`: 85 → `r1_K2`: 57 → `r2_K2`: 42 hộp `≤ 30 m`) và ghép `present.pdf` (5 slide). *Cải thiện vòng 2:* siết sai số đáy theo `ĐX-02` và kích thước Đơn A (`ĐX-04`), kéo `max|đáy|` từ `0,266 m` (`r1_T`) xuống `0,139 m` (`r2_K2`), lỗi kích thước Đơn A từ `2` xuống `0`.
- **Vinh (`L2`):** Xây dựng `checks.py` gồm 7 luật `rule_*` (bổ sung 4 luật mới `overlap`, `ground_ghost`, `yaw_align`, `center_shift`), lọc nhiễu nền VF `z ≤ -4 m` và tinh chỉnh bộ lọc độ phủ giảm cờ nhầm trên L2 từ `65` xuống `38` (`-41,5%`). *Cải thiện vòng 2:* giữ tỷ lệ cờ nhầm `R_CENTER_SHIFT` ≤ `6,90` cờ/10 hộp và hoàn thiện bộ `r2_L2_{T,K1,K2}.csv`.
- **Quy (`L3`):** Hoàn thiện `guideline_v0.md` (≤ 1 trang, 5 Rule ID), lập 4 đề xuất `cr_form.csv` (`ĐX-01`, `ĐX-02`, `ĐX-04` duyệt; `ĐX-03` chờ duyệt), ban hành `guideline_v1.md` và hoàn tất đủ 7 snapshot `L3` (`r0`: 72 → `r1_K2`: 62 → `r2_K2`: 49 hộp `≤ 30 m`). *Cải thiện vòng 2:* siết 3 hộp `Car` vượt ±5% và loại 13 hộp `> 30 m` đạt 0 vi phạm Đơn A.
- **Phong (`L4`):** Hoàn tất `r0_L4.csv` (77 hộp) và `r1_L4_T.csv` (81 hộp, 0 cờ starter); phụ trách gom `audit_log_r1/r2.csv` và lập báo cáo điểm yếu `member_report_v0/v1.md`. *Cải thiện vòng 2:* hoàn tất kiểm chéo K1/K2 cho L4 và chuẩn hóa ≥ 90% dòng audit có bằng chứng đo được.
- **Khoa (`L5`):** Hoàn tất `r0_L5.csv` (85 hộp) và `r1_L5_T.csv` (96 hộp); phụ trách nghiệm thu QC 5 (`qc5.csv`, `qc5-frames.csv`, `decision.md`) trên bộ snapshot v1 đã khóa. *Cải thiện vòng 2:* đảm bảo đủ hạn ngạch ≥ 60 cuboid, quét ≥ 5 frame tìm `E5` và ghi rõ ca chờ `ĐX-03`.
