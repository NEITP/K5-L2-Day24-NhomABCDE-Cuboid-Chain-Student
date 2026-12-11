# Báo cáo kiểm lỗi cuboid · Day 24 · NhomABCDE

**Phụ trách script:** Vinh  
**Mã nguồn:** `ket-qua/checks.py` (`7` luật `rule_*`)  
**Công cụ đo:** `scripts/script_eval.py`

## Đo trên cả 5 phần việc (đồng bộ `audit_log_r1/r2.csv` đầy đủ)

Mỗi vòng chạy đủ 10 bản trước sửa (`T` và `K1` của `L1`–`L5`), kể cả phần việc chưa có dòng audit. Lượt 2 đối chiếu với `T`, lượt 3 với `K1`, ghép theo tên bản, frame, ID và mã lỗi. Mỗi khóa cờ chỉ tính một lần. **Vòng 2 tạm tính** vì [K1 và K2 của L2](snapshots/README.md) là bản ngoại tuyến chờ Phong và Quý xác nhận trên CVAT. `K2` chỉ dùng để soát kết quả sau chỉnh.

| Vòng | Dòng audit | Ngoài mẫu | Audit so được | Recall (tử/mẫu) | Precision tối thiểu (tử/mẫu) | Tệp đối chiếu |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 · v0, 50 m | 58 | 9 | 49 | **15/49 = 30,6%** | **15/315 = 4,8%** | [JSON](script_eval_r1.json) · [Cờ](flags_eval_r1.csv) |
| 2 · v1, 30 m *(tạm tính)* | 13 | 0 | 13 | **0/13 = 0,0%** | **0/179 = 0,0%** | [JSON](script_eval_r2.json) · [Cờ](flags_eval_r2.csv) |

### Chi tiết theo mã lỗi và theo luật (`script_eval_r1.json` & `script_eval_r2.json`)

| Vòng | Mã lỗi / Luật | Audit | Cờ | Khớp | Recall | Precision tối thiểu | Ghi chú (`null` khi mẫu số = 0) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| V1 | `E1` (`R_YAW_ALIGN`) | 1 | 0 | 0 | `0/1 = 0,0%` | `null` (`0/0`) | `0` cờ vì PCA không phân biệt ngược đầu 180° (`#4395` cần camera) |
| V1 | **`E2` (`R_DAY`)** | **22** | **24** | **13** | **`13/22 = 59,1%`** | **`13/24 = 54,2%`** | Khớp **`13/13` (`100%`)** ca `> 0,30 m`; 9 ca còn lại (L1: 6, L5: 3) lệch `0,202–0,279 m` dưới ngưỡng cứng `0,30 m` |
| V1 | `E3` (`R_SIZE`) | 10 | 4 | 1 | `1/10 = 10,0%` | `1/4 = 25,0%` | Khớp `s02f05 #4465`; các ca còn lại chỉnh ôm cụm điểm trong giới hạn lớp `±15%` |
| V1 | `E6` (`R_PTS/OVERLAP/GROUND_GHOST`) | 5 | 0 | 0 | `0/5 = 0,0%` | `null` (`0/0`) | `8` ca E6 ngoài 50 m nằm ngoài mẫu; 5 ca trong mẫu là hộp ma tán cây/ego/sát ngưỡng điểm v0 |
| V1 | `E7` (`R_CENTER_SHIFT`) | 1 | 287 | 1 | `1/1 = 100,0%` | `1/287 = 0,3%` | Cờ nhầm chính do LiDAR chỉ chiếu 1 mặt/2 cạnh xe hướng cảm biến |
| V1 | `E8` (không có luật LiDAR) | 10 | 0 | 0 | `0/10 = 0,0%` | `null` (`0/0`) | Thuộc tính che khuất `occluded` cần ảnh camera, ngoài phạm vi 7 luật LiDAR |
| V2 | `E3` (`R_SIZE`) | 1 | 0 | 0 | `0/1 = 0,0%` | `null` (`0/0`) | `L4 #4853` (`h=2,137 m ≤ 2,205 m` trần Đơn A), người kiểm siết sát thân xe |
| V2 | `E7` (`R_CENTER_SHIFT`) | 1 | 179 | 0 | `0/1 = 0,0%` | `0/179 = 0,0%` | `L3 #3021` đã bật `occluded=1` nên luật bỏ qua ngay từ đầu |
| V2 | `E8` (không có luật LiDAR) | 11 | 0 | 0 | `0/11 = 0,0%` | `null` (`0/0`) | Chiếm `84,6%` (`11/13`) lỗi còn lọt vòng 2; toàn bộ `E2/E6` đã bị cổng QC chặn ở bước `T` |

Vòng 1 loại 8 `E6` nằm ngoài 50 m và 1 `E5` chưa có hộp để ghép ID (`audit_ngoai_mau = 9`). Vòng 2 gồm đủ `L1`, `L3`, `L4`, `L5` (`13` dòng), chưa có audit xác nhận của `L2`. Cờ chưa khớp cần kiểm lại trên ảnh và cụm điểm; không suy ra chất lượng tăng/giảm chỉ từ recall/precision giữa 2 vòng vì phạm vi (`50 m → 30 m`) và độ phủ audit đã thay đổi.

| Phần việc | Cờ T / K1 vòng 1 | Cờ T / K1 vòng 2 |
| --- | ---: | ---: |
| L1 | 32 / 27 | 27 / 22 |
| L2 | 38 / 38 | 20 / 13 |
| L3 | 18 / 15 | 12 / 11 |
| L4 | 44 / 45 | 26 / 26 |
| L5 | 30 / 28 | 12 / 10 |

### Vì sao cờ khớp hoặc bỏ sót

- **`R_DAY` (`E2`)** là luật bắt tốt nhất ở vòng 1: khớp **`13/22 = 59,1%`** tổng ca `E2` trong audit (và **`13/13 = 100%`** các ca vượt ngưỡng cứng `> 0,30 m` của `rule_day`, gồm 10 ca L2 và 3 ca L3), với precision tối thiểu `13/24 = 54,2%`. Chín ca không cờ (6 ca L1, 3 ca L5) đều có sai lệch `0,202–0,279 m` — vượt mục tiêu Gold `0,20 m` nên được người kiểm hạ đáy theo `ĐX-02`, nhưng vẫn dưới ngưỡng `0,30 m` của luật cứng (được hỗ trợ riêng qua cờ `--ground-out`).
- **`R_SIZE` (`E3`)** khớp `1/10` ca ở vòng 1 (`1/4` cờ). Ở vòng 2, `L4 s04f05 #4853` có `h = 2,137 m` nằm trong trần `2,205 m` của Car Đơn A, nên người kiểm siết sát thân xe về `1,92 m` còn phép kiểm giới hạn lớp bỏ sót.
- **`R_CENTER_SHIFT` (`E7`)** khớp `1/1` lỗi `E7` vòng 1 (`L4 s04f05 #4857`) với `1/287` cờ. Vòng 2 có `179` cờ `E7` nhưng không khớp `L3 s03f15 #3021` vì bản `r2_L3_K1` đã bật `occluded=1` nên luật bỏ qua; trong snapshot thật `#3021` dịch từ `x = 3,06 m → 2,72 m` (đã hiệu đính ghi chú trong `audit_log_r2.csv`).
- **`R_YAW_ALIGN` (`E1`)** không phân biệt 2 hướng ngược nhau `180°` khi dùng PCA nên `s02f05 #4395` cần camera xác nhận đầu xe. Tương tự, `10` ca `E8` vòng 1 và `11` ca `E8` vòng 2 cần ảnh camera, ngoài phạm vi 7 luật LiDAR.
- **`R_PTS`, `R_OVERLAP` và `R_GROUND_GHOST` (`E6`)** không khớp 5 ca `E6` trong mẫu vòng 1. Ví dụ `L3 s03f35 #3044` có 11 điểm (dưới ngưỡng 12 điểm của v0 nhưng trên 5 điểm của `R_PTS`); sau khi áp `ĐX-01` (v1: `≥ 5` điểm, `≥ 85%` ở `≤ ground + 0,22 m` và `p90 < 0,30 m`) hộp ma mặt đường như `#3044` bị bắt ngay lập tức.

### Minh họa 4 luật mới (ca thật & ca tự tạo kiểm chứng ngoài số đo)

1. **`R_GROUND_GHOST` (`E6`, cập nhật theo `ĐX-01`):** Ca thật `L3 s03f35 #3044` (`r = 41,0 m`, `11` điểm nhưng `10/11 = 90,9%` nằm sát mặt đường `≤ ground_z + 0,22 m`, `p90 = 0,004 m`) lọt qua v0 (`min 12 điểm`) nhưng bị `R_GROUND_GHOST` bản v1 gắn cờ chính xác (được kiểm hồi quy trong `tests/test_checks_feedback.py`).
2. **`R_OVERLAP` (`E6`):** Trong dữ liệu thật cả 5 phần việc không có cặp hộp trùng `BEV-IoU > 0,30` cùng tầng `z` sau bước tác giả `T`; ca minh họa tự tạo trong `tests/test_tools.py` (hai hộp `Car` giao nhau theo `z` với `BEV-IoU > 0,30`, **ghi riêng ngoài số đo thực tế**) xác nhận `rule_overlap` gắn cờ `E6` và bỏ qua khi 2 hộp không giao theo `z` hoặc `IoU ≤ 0,30`.
3. **`R_YAW_ALIGN` (`E1`):** Kiểm tra độ phủ 2 chiều `≥ 50%` trước khi chạy PCA giúp loại toàn bộ `4/4` cờ nhầm trên `r1_L2_K2`; ca minh họa tự tạo xoay `45°` so với trục cụm điểm (`≥ 20` điểm trên nền, phủ đủ 2 chiều trong `tests/test_checks_feedback.py`, ngoài số đo) xác nhận luật bắt đúng `E1`.
4. **`R_CENTER_SHIFT` (`E7`):** Ca cờ đúng thật ở `L4 s04f05 #4857`; bổ sung điều kiện độ phủ 2 chiều `≥ 50%` cắt cờ nhầm trên `r1_L2_K2` từ `48` xuống `26` cờ (`−45,8%`).

### Kiểm lại và tái lập

Bộ kiểm thử gồm `22` ca (`python -m unittest discover tests` PASS `22/22`). Các ca hình học kiểm riêng điểm tập trung một mặt, trục PCA, độ phủ, nhiễu nền `z ≤ −4 m`, kích thước Đơn A, biên `30 m` và phân vị chiều cao hộp ma. Đối chiếu [L1 và L5](ghi_chu_kiem_cheo_vinh.md) theo từng ID trong frame.

Tại thư mục gốc, đặt biến PowerShell `$vf` trỏ tới thư mục chứa `sequence_01`…`05` rồi chạy:

```powershell
foreach ($n in 1,2) {
    $lich = if ($n -eq 1) { "schedule.csv" } else { "schedule_r2.csv" }
    python scripts/script_eval.py ket-qua/checks.py "ket-qua/audit_log_r$n.csv" --snapshots ket-qua/snapshots --schedule "ket-qua/$lich" --data-vf $vf --round $n --flags-out "ket-qua/flags_eval_r$n.csv" --out "ket-qua/script_eval_r$n.json"
}
python -m labkit --checkpoint submit
```

## Bảy luật kiểm tra trong `ket-qua/checks.py`

Bảng dưới mô tả v0 sau khi chỉnh theo phản hồi. Vòng 2 áp dụng các thay đổi ở mục Đơn A (`guideline_v1.md`).

| Luật | Mã | Điều kiện gắn cờ |
| --- | --- | --- |
| `R_DAY` | `E2` | Đáy cách mặt đất ước lượng hơn `0,30 m` sau khi lọc nhiễu thấp `z ≤ −4 m` dưới nền VF |
| `R_SIZE` | `E3` | Kích thước vượt khoảng lớp Bảng 4.3 VF (v0: `±15%`; v1 Đơn A: `±5%` xe lớn, `±10%` Ped/Cyc) |
| `R_PTS` | `E6` | Dưới `5` điểm LiDAR trong hộp |
| `R_OVERLAP` | `E6` | `BEV-IoU > 0,30` và các hộp giao nhau theo trục `z` |
| `R_GROUND_GHOST` | `E6` | v0: `≥ 12` điểm và `> 85%` trong `±0,15 m` nền; v1 (`ĐX-01`): `≥ 5` điểm, `≥ 85%` ở `≤ ground + 0,22 m` và `p90 < 0,30 m` |
| `R_YAW_ALIGN` | `E1` | `Car/Truck/Bus` không che khuất, `≥ 20` điểm trên nền, phủ `≥ 50%` hai chiều và trục PCA lệch `> 30°` |
| `R_CENTER_SHIFT` | `E7` | Hộp không che khuất, `≥ 10` điểm, phủ `≥ 50%` hai chiều và trung điểm phân vị `5%–95%` lệch tâm `> 0,30 m` |

PCA cho biết trục của cụm điểm; cần đối chiếu camera để biết đầu và đuôi vật.

## Mốc lịch sử trước khi sửa luật trên pre-label L2

PointPillars Day 14 với cấu hình nhóm (`score_thr=0.5`) tạo **82 hộp** trên sáu khung L2, gồm 65 `Car`, 13 `Cyclist`, 4 `Pedestrian`. [Bản kiểm cũ](flags_L2_r0.csv) trên pre-label tạo **97 cờ trên 70 hộp**.

| Khung | Số hộp | Số cờ |
| --- | ---: | ---: |
| `s02f05` | 17 | 20 |
| `s02f15` | 18 | 21 |
| `s02f25` | 16 | 18 |
| `s02f35` | 11 | 17 |
| `s02f45` | 10 | 10 |
| `s02f55` | 10 | 11 |

Số cờ theo luật: `R_CENTER_SHIFT` 62, `R_DAY` 27, `R_YAW_ALIGN` 7, `R_SIZE` 1. Danh sách cờ đi kèm dùng ID xuất trực tiếp từ CVAT.

[Bản K2 L2 vòng 1](snapshots/r1_L2_K2.csv) lưu 60 hộp, trùng T và K1. Phép ghép với 82 hộp gốc cho chi phí sửa `19,0` đơn vị so với `60` đơn vị vẽ lại, tiết kiệm `68,3%`. Trên cùng 58 hộp trong phạm vi, số cờ `E7` giảm từ `8,28` xuống `4,48` trên 10 hộp, đạt mục tiêu `≤ 6,90`.

## Đối chiếu phản hồi của Quý và Phong

Chạy lại trên cùng `r1_L2_K2.csv` gồm 60 hộp (`58` hộp trong `≤ 50 m`), đối chiếu cặp frame và ID trước và sau thay đổi:

| Luật | Trước | Sau | Kết quả đối chiếu |
| --- | ---: | ---: | --- |
| `R_DAY` · `E2` | 11 | 10 | Giữ đúng 10 ID trong phản hồi và loại cờ nhầm ở `s02f35/4467`. |
| `R_YAW_ALIGN` · `E1` | 4 | 0 | Loại cả 4 cờ trục PCA mà người kiểm đánh giá là nhầm. |
| `R_CENTER_SHIFT` · `E7` | 48 | 26 | Loại 22 cờ; 26 cờ còn lại thuộc danh sách cờ nhầm một mặt LiDAR. |
| `R_SIZE` · `E3` | 2 | 2 | `s02f05/4465` xác nhận thiếu dài; `s02f15/4466` là xe điện đỗ trống cần xóa `E6`. |
| **Tổng** | **65** | **38** | **Bớt 27 cờ, không phát sinh ID mới theo từng luật.** |

Ở `s02f35/4467`, ước lượng nền cũ bị kéo xuống `−13,179 m` bởi `35/526` điểm rất thấp. Lọc các điểm `z ≤ −4 m` đưa nền về `−1,818 m` và sai lệch đáy còn **`+0,033 m`**. Cả 10 cờ `E2` được giữ có ID `4436, 4440, 4443, 4428, 4379, 4380, 4386, 4408, 4468, 4451`.

### Việc chỉnh nhãn được ghi trong phản hồi L2

- **Xóa 4 hộp:** `s02f05/4463` (`59,9 m`) và `s02f05/4464` (`52,8 m`) ngoài phạm vi; `s02f15/4466` xe điện đỗ trống; `s02f15/4449` hộp ma ở tán cây.
- **`E1` nặng:** `s02f05/4395` xoay yaw từ `~265°` sang `85°` theo đầu xe trên ảnh.
- **`E3`:** `s02f05/4465` (`Cyclist`), kéo chiều dài `1,25 m → 1,72 m`.
- **`E5`:** Hai ca nặng ở `s02f35` là người đi xe tay ga (`21,3 m`, `~120` điểm) và người áo đen (`27,6 m`, `~32` điểm).
- **`E8`:** Phản hồi ghi đã bật che khuất ở vòng 1 nhưng bản xuất Task `#39` giữ `occluded=0` (đã xử lý trong chuỗi vòng 2).

[Tệp cờ sau thay đổi](flags_L2_r1_K2_sau_phan_hoi.csv).

## Vòng 2 theo Đơn A đã duyệt

Áp dụng `ĐX-01`, `ĐX-02` và `ĐX-04` trên [guideline v1](guideline_v1.md). Profile `v1` dùng phạm vi ngang `30 m`, dung sai `±5%` (`Car/Truck/Bus`) và `±10%` (`Cyclist/Pedestrian`). Luật `R_GROUND_GHOST` dùng tối thiểu `5` điểm, tỷ lệ `≥ 85%` ở `≤ ground + 0,22 m` và `p90 < 0,30 m`. Tùy chọn `--ground-out` xuất riêng kiểm tra mục tiêu đáy `0,20 m`.

[Bản tác giả L2 vòng 2](snapshots/r2_L2_T.csv) gồm `39` hộp trong `≤ 30 m` (loại `22` hộp `> 30 m` và xe điện đỗ trống, xoay `#4395`, chỉnh đáy 13 hộp, bổ sung 2 vật ở `s02f35`). Cổng QC tạo **20 cờ `E7`** (đều thuộc nhóm cờ nhầm một mặt LiDAR); trong [bảng kiểm đáy](ground_r2_L2_T.csv), `38/39` hộp có `|gap| ≤ 0,20 m`, riêng `s02f05/4395` cần kiểm lại đáy trên CVAT. [Nhật ký chỉnh](review_changes_r2_L2_T.csv).

### Sau hai lượt ngoại tuyến L2

Từ `r2_L2_T`, áp dụng `8` sửa đổi `E8` từ QC 5 rồi rà camera/LiDAR đề xuất thêm `9` sửa đổi `E8`. Số cờ `E7` lần lượt là `20`, `13` và `8` trên `39` hộp (do luật bỏ qua hộp có `occluded=1`, không suy diễn thành cải thiện tâm). [Bằng chứng](review_delta_L2_r2_offline.csv) · [Cờ còn lại](flags_r2_L2_K2.csv) · [Trạng thái duyệt](snapshots/README.md).
