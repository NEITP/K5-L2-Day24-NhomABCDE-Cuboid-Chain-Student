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

## Ghi nhận cá nhân & kết quả cải thiện vòng 2

- **Tien (`L1`):** Dựng lịch 30 frame (`schedule.csv`, `schedule_r2.csv`), chốt cấu hình `best_config.json`, nâng cấp CVAT `v2.83.0`, hoàn thiện đủ 7/7 snapshot `L1` (`r0`: 85 → `r1_K2`: 57 → `r2_K2`: 42 hộp `≤ 30 m`), merge 5 nhánh và hoàn thiện `present.pdf` (5 slide). *Cải thiện vòng 2:* siết đáy theo `ĐX-02` và kích thước Đơn A (`ĐX-04`), kéo `max|đáy|` từ `0,266 m` (`r1_T`) xuống `0,139 m` (`r2_K2`), giảm lỗi `(E2+E3)/10 hộp` từ `0,526` về `0,000` (đạt 100% mục tiêu `≤ 0,200`).
- **Vinh (`L2`):** Xây dựng `checks.py` gồm 7 luật `rule_*`, thêm 7 unit test hồi quy (`22/22` PASS), đo `script_eval.py` vòng 1 (`Recall 4/15 = 26,7%`, `R_DAY 3/3 = 100%`, `Precision 3/4 = 75%`) & vòng 2, hoàn thiện `r0`, `r1_{T,K1,K2}` và `r2_L2_T` (`39` hộp). *Cải thiện vòng 2:* giảm cờ `R_CENTER_SHIFT` trên 58 hộp L2 từ `8,28` xuống `4,48` cờ/10 hộp (đạt 100% mục tiêu `≤ 6,90`).
- **Quy (`L3`):** Ban hành `guideline_v0.md` (≤ 1 trang, 5 Rule ID), lập 4 đề xuất `cr_form.csv` (`ĐX-01/02/04` duyệt, `ĐX-03` chờ duyệt), ban hành `guideline_v1.md` và hoàn tất đủ 7/7 snapshot `L3` (`r0`: 72 → `r1_K2`: 62 → `r2_K2`: 49 hộp `≤ 30 m`) cùng log QC/QA L3. *Cải thiện vòng 2:* giảm `E2/10 hộp` từ `0,476` (`3/63`) xuống `0,000` (`0/49`, đạt 100% mục tiêu `≤ 0,100`).
- **Phong (`L4`):** Hoàn tất đủ 7/7 snapshot `L4` (`r0`: 77 → `r1_K2`: 73 → `r2_K2`: 42 hộp `≤ 30 m`), gom `audit_log_r1.csv` (`43` dòng, 100% đủ bằng chứng) & `audit_log_r2.csv` (`5` dòng) và lập `member_report_v0.md`, `member_report_v1.md`. *Cải thiện vòng 2:* giảm `E3/10 hộp` từ `0,741` (`6/81`) xuống `0,238` (`1/42`, đạt 100% mục tiêu `≤ 0,250`).
- **Khoa (`L5`):** Hoàn tất đủ 7/7 snapshot `L5` (`r0`: 85 → `r1_K2`: 96 → `r2_K2`: 46 hộp `≤ 30 m`), thực hiện nghiệm thu QC 5 đầy đủ (`qc5.csv` 64 hộp `≥ 60`, `qc5-frames.csv` 6 frame `≥ 5`, `decision.md` & `qc5.pdf` kết luận **`Hold`** minh bạch kèm CI Wilson 95% `1,6–12,9%`), đo chi phí pre-label toàn nhóm (`131,1`, tiết kiệm `39,9%`) và hiệu suất (`153,88` cuboid/giờ).
