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

- **Tien (`L1`):** Dựng lịch 30 frame (`schedule.csv`, `schedule_r2.csv`), chốt cấu hình `best_config.json`, nâng cấp CVAT `v2.83.0`, hoàn thiện đủ 7/7 snapshot `L1` (`r0`: 85 → `r1_K2`: 57 → `r2_K2`: 42 hộp `≤ 30 m`), hợp nhất 5 nhánh và hoàn thiện `present.pdf` (5 slide). *Cải thiện vòng 2:* siết đáy theo `ĐX-02` và kích thước Đơn A (`ĐX-04`), kéo `max|đáy|` từ `0,266 m` (`r1_T`) xuống `0,139 m` (`r2_K2`), giảm lỗi `(E2+E3)/10 hộp` từ `1,404` (`8/57`, mốc CR `0,526`) về `0,000` (`0/42`, đạt **100%** mục tiêu `≤ 0,200`).
- **Vinh (`L2`):** Xây dựng 7 luật QC trong `ket-qua/checks.py` và bộ `22/22` unit test. Đo `script_eval.py` trên đủ `T` và `K1` cả 5 phần việc cho recall vòng 1 là `15/49 = 30,6%` (riêng `R_DAY` khớp `13/22 = 59,1%`, `13/13` ca `> 0,30 m`) và vòng 2 là `0/13 = 0%` (do cổng QC đã chặn `E2/E6`, `11/13` lỗi còn lại là `E8` camera). *Cải thiện vòng 2:* giảm cờ `R_CENTER_SHIFT` từ `48/58` (`8,28`) xuống `26/58` (`4,48` cờ/10 hộp, đạt **100%** mục tiêu `≤ 6,90`). Hai tệp `r2_L2_K1/K2.csv` là bản ngoại tuyến chờ Phong và Quý xác nhận trên CVAT.
- **Quy (`L3`):** Ban hành `guideline_v0.md` (≤ 1 trang, 6 Rule ID), lập 4 đề xuất `cr_form.csv` (`ĐX-01/02/04` duyệt, `ĐX-03` chờ duyệt), ban hành `guideline_v1.md` và hoàn tất đủ 7/7 snapshot `L3` (`r0`: 72 → `r1_K2`: 62 → `r2_K2`: 49 hộp `≤ 30 m`) cùng log QC/QA L3. *Cải thiện vòng 2:* giảm `E2/10 hộp` từ `0,476` (`3/63`) xuống `0,000` (`0/49`, đạt **100%** mục tiêu `≤ 0,100`).
- **Phong (`L4`):** Hoàn tất đủ 7/7 snapshot `L4` (`r0`: 77 → `r1_K2`: 73 → `r2_K2`: 42 hộp `≤ 30 m`), gom `audit_log_r1.csv` (`58` dòng, đủ `L1–L5`, `100%` đủ bằng chứng) & `audit_log_r2.csv` (`13` dòng, `L1/L3/L4/L5`) và lập `member_report_v0.md`, `member_report_v1.md` (`6,76/7,00` điểm cải thiện). *Cải thiện vòng 2:* giảm `E3/10 hộp` từ `0,741` (`6/81`) xuống `0,238` (`1/42`, đạt **100%** mục tiêu `≤ 0,250`).
- **Khoa (`L5`):** Hoàn tất đủ 7/7 snapshot `L5` (`r0`: 85 → `r1_K2`: 96 → `r2_K2`: 46 hộp `≤ 30 m`), thực hiện nghiệm thu QC 5 đầy đủ khớp bản v1 (`qc5.csv` 64 hộp `≥ 60`, `0` nặng, `3/64 = 4,69%` chính, `5` nhẹ, `2` chờ `ĐX-03`; `qc5-frames.csv` `0/6` frame E5; `decision.md` & `qc5.pdf` kết luận **`Hold`** kèm CI Wilson 95% `1,6–12,9%`), đo chi phí pre-label toàn nhóm (`131,1`, tiết kiệm `39,9%`) và hiệu suất (`153,88` cuboid/giờ). *Cải thiện vòng 2:* giảm cờ `checks.py/10 hộp` trên cùng phiên bản script từ `3,125` (`30/96`, bản trước lọc `4,792`) xuống `2,609` (`12/46`, đạt **82,6%** mục tiêu `2,500`).
