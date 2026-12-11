# Slide 4 · Kết quả 7 luật QC trên 5 phần việc

| Vòng | Recall | Precision tối thiểu |
| --- | ---: | ---: |
| 1 · 50 m (đủ L1–L5) | 15/49 = 30,6% | 15/315 = 4,8% |
| 2 · 30 m, tạm tính | 0/13 = 0,0% | 0/179 = 0,0% |

- **`R_DAY` (`E2`)** khớp `13/22` (`59,1%`) lỗi đáy vòng 1 — riêng nhóm vượt ngưỡng cứng `> 0,30 m` khớp **`13/13` (`100%`)**, precision tối thiểu `13/24` (`54,2%`). Lọc nhiễu dưới `−4 m` loại cờ nhầm ở L2 `#4467`, sai lệch còn `+0,033 m`.
- **`R_CENTER_SHIFT` (`E7`)** giảm từ `48` xuống `26` cờ trên cùng `58` hộp L2 vòng 1 (`−45,8%`). Cụm LiDAR tập trung trên một mặt xe có thể kéo lệch tâm ước lượng.
- **Giới hạn vòng 2 (`0/13`):** `11/13` (`84,6%`) là `E8` (`occluded`) cần camera, `1` ca `E3` vẫn nằm trong dung sai Đơn A (`#4853`), `1` ca `E7` đã bật `occluded=1` (`#3021`). Audit vòng 2 bao phủ `L1`, `L3`, `L4`, `L5`; `L2 K1/K2` chờ xác nhận bản ngoại tuyến.

[Phép đo trên T và K1](script_report.md) · [Tình trạng bàn giao](snapshots/README.md)
