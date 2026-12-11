# Báo cáo kiểm lỗi cuboid · Day 24 · L2

**Phụ trách script** Vinh
**Mã nguồn** `ket-qua/checks.py`
**Công cụ đo** `scripts/script_eval.py`

## Đo trên cả 5 phần việc

Dùng lịch và nhật ký tổng hợp tại 02e7018. Mỗi vòng chạy đủ 10 bản trước sửa, kể cả phần việc chưa có dòng audit. Lượt 2 đối chiếu với T, lượt 3 với K1, ghép theo tên bản, frame, ID và mã lỗi. Mỗi khóa cờ chỉ tính một lần. **Vòng 2 tạm tính** vì [K1 và K2 của L2](snapshots/README.md) là bản ngoại tuyến chờ người kiểm xác nhận. K2 chỉ dùng để soát kết quả sau chỉnh.

| Vòng | Dòng audit | Ngoài mẫu | Recall | Precision tối thiểu | Tệp đối chiếu |
| --- | ---: | ---: | ---: | ---: | --- |
| 1 · v0, 50 m | 43 | 9 | **15/34 = 44,1%** | **15/315 = 4,8%** | [JSON](script_eval_r1.json) · [Cờ](flags_eval_r1.csv) |
| 2 · v1, 30 m | 5 | 0 | **0/5 = 0%** | **0/179 = 0%** | [JSON](script_eval_r2.json) · [Cờ](flags_eval_r2.csv) |

Vòng 1 loại 8 E6 nằm ngoài 50 m và 1 E5 chưa có hộp để ghép ID. Vòng 2 chỉ có audit L3 và L4. Cờ chưa khớp cần kiểm lại trên ảnh và cụm điểm. Không thể suy ra tỷ lệ báo nhầm hay kết luận chất lượng tăng giảm từ hai tỷ lệ trên vì phạm vi và độ phủ audit đã thay đổi. Khi mẫu số bằng 0, JSON ghi `null`.

| Phần việc | Cờ T / K1 vòng 1 | Cờ T / K1 vòng 2 |
| --- | ---: | ---: |
| L1 | 32 / 27 | 27 / 22 |
| L2 | 38 / 38 | 20 / 13 |
| L3 | 18 / 15 | 12 / 11 |
| L4 | 44 / 45 | 26 / 26 |
| L5 | 30 / 28 | 12 / 10 |

### Vì sao cờ khớp hoặc bỏ sót

- **R_DAY** khớp nhiều ca nhất vòng 1, recall E2 là 13/15 và precision tối thiểu là 13/24. Hai ca L1 lệch 0,264 và 0,262 m vượt mục tiêu 0,20 m nhưng vẫn dưới ngưỡng lỗi cứng 0,30 m.
- **R_SIZE** khớp 1/9 ca E3 vòng 1 với 1/4 cờ. Vòng 2, chiều cao xe L4 số 4853 là 2,137 m, còn trong trần 2,205 m. Người kiểm chỉnh cho sát xe nên phép kiểm giới hạn lớp bỏ sót ca này.
- **R_CENTER_SHIFT** khớp 1/1 lỗi E7 vòng 1 với 1/287 cờ. Vòng 2 có 179 cờ E7, không khớp ca duy nhất trong audit. Bản K1 L3 số 3021 đã bật che khuất nên luật bỏ qua ngay từ đầu. Tọa độ x trong CSV là 3,06 m, cần đối chiếu với mô tả thay đổi từ 2,72 m của audit.
- **R_YAW_ALIGN** không phân biệt hai hướng cách nhau 180° khi dùng PCA. Hộp 4395 cần camera để xác định đầu xe. Ba E8 vòng 2 cũng cần bằng chứng camera, ngoài phạm vi bảy luật LiDAR.
- **R_PTS, R_OVERLAP và R_GROUND_GHOST** không khớp 5 ca E6 trong mẫu vòng 1. Ví dụ L3 số 3044 có 11 điểm, dưới mức tối thiểu 12 của luật hộp ma v0 nhưng trên ngưỡng ít điểm. Hộp này ở 41 m, ngoài phạm vi v1. Không tính ca minh họa vào kết quả thực tế.

### Kiểm lại và tái lập

Bộ kiểm thử gồm 22 ca. Các ca hình học kiểm riêng điểm tập trung một mặt, trục PCA, độ phủ, nhiễu nền, kích thước, biên 30 m và phân vị chiều cao hộp ma. Đối chiếu [L1 và L5](ghi_chu_kiem_cheo_vinh.md) theo từng ID trong frame. Xem [nội dung slide 4](slide4_script_vinh.md).

Tại thư mục gốc, đặt biến PowerShell `$vf` trỏ tới thư mục chứa sequence_01…05 rồi chạy lệnh sau.

```powershell
foreach ($n in 1,2) {
    $lich = if ($n -eq 1) { "schedule.csv" } else { "schedule_r2.csv" }
    python scripts/script_eval.py ket-qua/checks.py "ket-qua/audit_log_r$n.csv" --snapshots ket-qua/snapshots --schedule "ket-qua/$lich" --data-vf $vf --round $n --flags-out "ket-qua/flags_eval_r$n.csv" --out "ket-qua/script_eval_r$n.json"
}
python -m labkit --checkpoint submit
```

## Bảy luật kiểm tra

Bảng dưới mô tả v0 sau khi chỉnh theo phản hồi. Vòng 2 áp dụng các thay đổi ở mục Đơn A.

| Luật | Mã | Điều kiện gắn cờ |
| --- | --- | --- |
| R_DAY | E2 | Đáy cách mặt đất ước lượng hơn 0,30 m sau khi lọc nhiễu thấp dưới nền VF |
| R_SIZE | E3 | Kích thước vượt khoảng lớp với dung sai 15% |
| R_PTS | E6 | Dưới 5 điểm LiDAR trong hộp |
| R_OVERLAP | E6 | IoU mặt bằng lớn hơn 0,30 và các hộp giao nhau theo trục z |
| R_GROUND_GHOST | E6 | Ít nhất 12 điểm và hơn 85% điểm cách mặt đất ước lượng tối đa 0,15 m |
| R_YAW_ALIGN | E1 | Car, Truck hoặc Bus ít che khuất, ít nhất 20 điểm trên nền, cụm điểm phủ ≥50% hai chiều và trục PCA lệch hơn 30° |
| R_CENTER_SHIFT | E7 | Ít nhất 10 điểm trong hộp ít che khuất, độ phủ ≥50% hai chiều và trung điểm dải phân vị 5%–95% lệch tâm hơn 0,30 m |

PCA cho biết trục của cụm điểm. Cần đối chiếu camera để biết đầu và đuôi vật.

## Mốc lịch sử trước khi sửa luật trên pre-label L2

PointPillars Day 14 với cấu hình nhóm (score_thr=0,5) tạo **82 hộp** trên sáu khung L2, gồm 65 Car, 13 Cyclist, 4 Pedestrian. [Bản kiểm cũ](flags_L2_r0.csv) trên pre-label tạo **97 cờ trên 70 hộp**.

| Khung | Số hộp | Số cờ |
| --- | ---: | ---: |
| s02f05 | 17 | 20 |
| s02f15 | 18 | 21 |
| s02f25 | 16 | 18 |
| s02f35 | 11 | 17 |
| s02f45 | 10 | 10 |
| s02f55 | 10 | 11 |

Số cờ theo luật: R_CENTER_SHIFT 62, R_DAY 27, R_YAW_ALIGN 7, R_SIZE 1. Danh sách cờ đi kèm dùng ID xuất trực tiếp từ CVAT.

[Bản K2 L2 vòng 1](snapshots/r1_L2_K2.csv) lưu 60 hộp, trùng T và K1. Phép ghép với 82 hộp gốc cho chi phí sửa 19,0 đơn vị so với 60 đơn vị vẽ lại, tiết kiệm 68,3%. Trên cùng 58 hộp trong phạm vi, số cờ E7 giảm từ 8,28 xuống 4,48 trên 10 hộp, đạt mục tiêu ≤6,90.

## Đối chiếu phản hồi của Quý và Phong

Chạy lại trên cùng `r1_L2_K2.csv` gồm 60 hộp, trong đó 58 hộp nằm trong phạm vi 50 m. Bảng dùng cặp frame và ID để đối chiếu danh sách cờ trước và sau thay đổi.

| Luật | Trước | Sau | Kết quả đối chiếu |
| --- | ---: | ---: | --- |
| R_DAY · E2 | 11 | 10 | Giữ đúng 10 ID trong phản hồi và loại cờ nhầm ở `s02f35/4467`. |
| R_YAW_ALIGN · E1 | 4 | 0 | Loại cả 4 cờ trục PCA mà người kiểm đánh giá là nhầm. |
| R_CENTER_SHIFT · E7 | 48 | 26 | Loại 22 cờ. 26 cờ còn lại đều thuộc danh sách 48 cờ được đánh giá là nhầm. |
| R_SIZE · E3 | 2 | 2 | `s02f05/4465` được xác nhận thiếu dài. `s02f15/4466` là xe điện đỗ trống cần bỏ nhãn Cyclist. |
| **Tổng** | **65** | **38** | **Bớt 27 cờ, không phát sinh ID mới theo từng luật.** |

Ở `s02f35/4467`, ước lượng nền cũ bị kéo xuống −13,179 m bởi 35/526 điểm rất thấp trong vùng tìm nền. Lọc các điểm có `z ≤ −4 m` trước khi tính phân vị cho nền −1,818 m và sai lệch đáy **+0,033 m**. Vì vậy ca này không cần hạ hộp. Cả 10 cờ E2 được giữ có ID `4436, 4440, 4443, 4428, 4379, 4380, 4386, 4408, 4468, 4451`.

E7 dùng trung điểm phân vị 5%–95% theo trục dài/rộng của hộp, với tối thiểu 10 điểm, độ phủ ≥50% mỗi chiều và ngưỡng lệch tâm >0,30 m. R_YAW_ALIGN cũng kiểm độ phủ trước PCA. PCA suy ra trục, còn trường hợp đảo đầu 180° cần nhìn ảnh camera. Kết quả lọc trên L2 là phép đối chiếu với ghi chú của người kiểm, chưa phải số recall/precision chính thức toàn nhóm.

### Việc chỉnh nhãn được ghi trong phản hồi

- **Xóa 4 hộp.** `s02f05/4463` (59,9 m) và `s02f05/4464` (52,8 m) ngoài phạm vi. `s02f15/4466` là xe điện đỗ trống. `s02f15/4449` là hộp ma ở tán cây theo người kiểm.
- **E1 nặng.** `s02f05/4395` xoay yaw từ khoảng 265° sang 85° theo hướng đầu xe trên ảnh.
- **E3.** `s02f05/4465` là Cyclist. Chiều dài đề xuất từ 1,25 m lên 1,72 m.
- **E5.** Hai ca nặng ở `s02f35` là người đi xe tay ga (21,3 m, khoảng 120 điểm) và người áo đen (27,6 m, khoảng 32 điểm). Bảy ca chính gồm một xe máy áo đỏ ở `s02f05`, ba vật ở `s02f15`, xe phía sau hộp 4428 ở `s02f25` và hai MPV trắng sau Audi ở `s02f45` và `s02f55`.
- **E8.** Phản hồi ghi đã bật che khuất cho 21 hộp. Bản lưu đọc lại từ Task #39 có 60 hộp, tất cả vẫn mang `occluded=0`. Cần snapshot có các sửa đổi đã lưu hoặc danh sách ID để nối từng ca. Tọa độ và kích thước đầy đủ của các vật E5 cũng cần lấy từ bản người kiểm đã chỉnh.

[Tệp cờ sau thay đổi](flags_L2_r1_K2_sau_phan_hoi.csv). Đã chạy 19 kiểm thử, gồm 4 ca hồi quy cho nhiễu nền, lệch tâm và độ phủ khi đo yaw.

## Vòng 2 theo Đơn A đã duyệt

Áp dụng mục ĐX-01, ĐX-02 và ĐX-04 trên [guideline của Quý](https://github.com/NEITP/K5-L2-Day24-NhomABCDE-Cuboid-Chain-Student/blob/0099110/ket-qua/guideline_v1.md). Profile v1 dùng phạm vi ngang 30 m, dung sai kích thước ±5% cho Car/Truck/Bus và ±10% cho Cyclist/Pedestrian. Luật hộp ma mặt đường dùng tối thiểu 5 điểm, tỷ lệ ≥85% ở độ cao tương đối ≤0,22 m và p90 <0,30 m. Cần đối chiếu camera khi quyết định loại hộp. E2 cứng vẫn dùng ngưỡng >0,30 m. Tùy chọn `--ground-out` xuất riêng kiểm tra mục tiêu 0,20 m.

[Bản tác giả L2 vòng 2](snapshots/r2_L2_T.csv) được chuẩn bị ngoại tuyến từ bản K2 Task #39, ảnh camera và LiDAR VF. Trong 60 hộp, 22 nằm ngoài 30 m. Đã bỏ hộp xe điện đỗ trống, xoay hộp 4395 theo phản hồi, chỉnh đáy 13 hộp và bổ sung 2 vật ở `s02f35`. Hộp scooter mới có 127 điểm LiDAR bên trong và hộp người đi bộ mới có 34 điểm. Kết quả có 39 hộp trong phạm vi trên đủ 6 frame. [Nhật ký chỉnh](review_changes_r2_L2_T.csv)

Cổng QC tạo **20 cờ E7**. Cả 20 ID nằm trong nhóm cờ E7 được báo nhầm ở vòng 1. Trong [bảng kiểm đáy](ground_r2_L2_T.csv), 38 hộp có sai lệch đáy ≤0,20 m, riêng `s02f05/4395` thiếu dải điểm nền ở góc Side nên chưa đo được tin cậy. Đã ghi che khuất cho người đi bộ mới theo ảnh quan sát. Danh sách 21 ID của vòng 1 chưa có bản xuất để đối chiếu. Số ca vòng 2 được ghi riêng theo phạm vi mới.

### Sau hai lượt ngoại tuyến

Từ bản T, áp dụng 8 sửa đổi E8 của QC5 rồi rà lại các cụm LiDAR và ảnh camera, đề xuất thêm 9 sửa đổi E8. Số cờ E7 lần lượt là 20, 13 và 8 trên 39 hộp. Luật bỏ qua hộp che khuất nên mức giảm này không chứng minh tâm hộp đã chính xác hơn. Giữ nguyên hình học vì các cụm tập trung ở một mặt hoặc hai cạnh gần cảm biến. [Bằng chứng](review_delta_L2_r2_offline.csv) · [Cờ còn lại](flags_r2_L2_K2.csv) · [Trạng thái duyệt](snapshots/README.md).
