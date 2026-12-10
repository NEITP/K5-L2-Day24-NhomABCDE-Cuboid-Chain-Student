# Báo cáo kiểm lỗi cuboid · Day 24 · L2

**Phụ trách script** Vinh
**Mã nguồn** `ket-qua/checks.py`
**Công cụ đo** `scripts/script_eval.py`

| Luật | Mã | Điều kiện gắn cờ |
| --- | --- | --- |
| R_DAY | E2 | Đáy cách mặt đất ước lượng hơn 0,30 m |
| R_SIZE | E3 | Kích thước vượt khoảng lớp với dung sai 15% |
| R_PTS | E6 | Dưới 5 điểm LiDAR trong hộp |
| R_OVERLAP | E6 | IoU mặt bằng lớn hơn 0,30 và các hộp giao nhau theo trục z |
| R_GROUND_GHOST | E6 | Ít nhất 12 điểm và hơn 85% điểm cách mặt đất ước lượng tối đa 0,15 m |
| R_YAW_ALIGN | E1 | Car, Truck hoặc Bus ít che khuất, ít nhất 20 điểm trên nền, trục PCA lệch hơn 30° |
| R_CENTER_SHIFT | E7 | Ít nhất 20 điểm trên nền, hộp ít che khuất và trung vị XY lệch tâm hơn 0,45 m |

PCA cho biết trục của cụm điểm. Cần đối chiếu camera để biết đầu và đuôi vật.

## Chạy trên pre-label L2

PointPillars Day 14 với cấu hình nhóm (score_thr=0,5) tạo **82 hộp** trên sáu khung L2, gồm 65 Car, 13 Cyclist, 4 Pedestrian. Kiểm tra tập pre-label tạo **97 cờ trên 70 hộp**.

| Khung | Số hộp | Số cờ |
| --- | ---: | ---: |
| s02f05 | 17 | 20 |
| s02f15 | 18 | 21 |
| s02f25 | 16 | 18 |
| s02f35 | 11 | 17 |
| s02f45 | 10 | 10 |
| s02f55 | 10 | 11 |

Số cờ theo luật: R_CENTER_SHIFT 62, R_DAY 27, R_YAW_ALIGN 7, R_SIZE 1. Danh sách cờ đi kèm dùng ID xuất trực tiếp từ CVAT.

## Kiểm thử

Đã chạy qua 15 kiểm thử của repo và 10 kiểm thử hình học tự tạo. Các ca gồm chồng hộp, hai hộp tiếp giáp, hai hộp tách theo trục z, cụm điểm sát đất, trục PCA lệch, hướng đối nhau và cụm điểm lệch tâm. Số ca tự tạo được ghi riêng với số cờ trên dữ liệu L2.

## Đo hai vòng và vận hành QC

| Vòng | Snapshot trước kiểm cần chấm | Recall / precision |
| --- | --- | --- |
| 1 | `r1_L*_T.csv`, `r1_L*_K1.csv` | Chờ nhật ký và snapshot của nhóm |
| 2 | `r2_L*_T.csv`, `r2_L*_K1.csv` | Chờ nhật ký và snapshot của nhóm |

Nhánh audit được kiểm tra hiện có tiêu đề CSV. Khi có dữ liệu thực, recall lấy số cờ khớp chia cho số lỗi audit đối chiếu được. Precision tối thiểu lấy số cờ khớp chia cho số cờ duy nhất. Mở các cờ chưa khớp bằng BEV trên đúng snapshot trước khi kết luận. Mẫu số bằng 0 được báo là `null`.

Ưu tiên rà lỗi E7 vì luật lệch tâm tạo nhiều cờ nhất. Với vật bị che hoặc point cloud tập trung trên một mặt, đối chiếu thêm camera trước khi sửa hộp. Chỉnh ngưỡng vòng 2 sau khi Coach duyệt yêu cầu thay đổi.


## QC vòng 1 trên các bản tác giả đã có

Đã chạy `checks.py` trên bốn bản `r1_L*_T.csv` và dữ liệu VF. Phạm vi kiểm là tâm hộp cách LiDAR tối đa 50 m. Các cờ cần được đối chiếu với nhật ký và ảnh trước khi ghi nhận lỗi.

| Phần việc | Nguồn snapshot | Frame | Tổng hộp | Hộp trong phạm vi | Số cờ |
| --- | --- | ---: | ---: | ---: | ---: |
| L1 | `feat/hoso-tien`, `d0e32b5` | 6 | 57 | 57 | 52 |
| L2 | CVAT local, Task #39, bản tác giả của Vinh | 6 | 60 | 58 | 65 |
| L4 | `feat/audit-phong`, `1a5a725` | 6 | 81 | 75 | 65 |
| L5 | `feat/qa-khoa`, `bccdd20` | 6 | 96 | 96 | 46 |
| **Tổng** | 4 phần việc | **24** | **294** | **286** | **228** |

R_CENTER_SHIFT tạo 206/228 cờ, R_YAW_ALIGN tạo 9, R_DAY tạo 11 và R_SIZE tạo 2. Hộp 4467 ở `s02f35` minh họa vấn đề của R_DAY. Mặt đường cạnh thân xe ở khoảng −1,8 m trong khi script ước lượng −13,18 m. Với R_CENTER_SHIFT, các điểm LiDAR dồn về mặt xe gần cảm biến có thể làm trung vị lệch khỏi tâm. Ca `s02f15/4436` cần đối chiếu ảnh và hai biên thân trước khi dịch hộp.

Đối chiếu các nhánh nhóm ở các mốc trên cho thấy còn thiếu bản tác giả L3, các bản K1 để đánh giá vòng 1 và các dòng audit đã xác nhận. Chưa tính recall hoặc precision chính thức. Vòng 2 cần guideline đã duyệt và các snapshot theo lịch vòng 2. Dùng nhật ký do thành viên kiểm thực tế xác nhận khi nối theo `frame`, `box_id`, `luot` và `ma_loi`.

Đã chạy lại bộ kiểm thử của repo ở chế độ UTF-8 và đạt 15/15.

### Snapshot K1 của L2

Vinh xác nhận Quý đã đồng ý với lượt K1. Đã xuất bản hiện tại của CVAT Task #39 thành `r1_L2_K1.csv`. So sánh với `r1_L2_T.csv` cho 60 hộp trên 6 frame, 0 thêm, 0 xóa và 0 chỉnh theo ID, lớp, tọa độ, kích thước, hướng và cờ che khuất. Audit lỗi của người kiểm chưa có trên nhánh nhóm. Bản K1 là đầu vào chuyển Phong kiểm K2.

### Chốt snapshot K2 của L2

Vinh xác nhận Phong đã duyệt lượt K2. Đã xuất trạng thái đang lưu ở CVAT Task #39 thành `r1_L2_K2.csv`. Bản K2 gồm 60 hộp trên 6 frame và trùng K1 theo ID, lớp, tọa độ, kích thước, góc xoay và cờ che khuất.

Đã kiểm 58 hộp có tâm trong phạm vi 50 m và ghi 65 cờ. Cờ cần được đối chiếu với dữ liệu và nhật ký lỗi đã xác nhận. Nhánh audit của nhóm hiện mới có tiêu đề. Chưa tính recall và precision chính thức.

Chi phí sửa L2 theo công thức đề bài là 19,0 đơn vị so với 60 đơn vị vẽ lại, tương ứng giảm 68,3% chi phí quy ước. Đây là phép đo từ prelabel gốc đến bản được duyệt, theo ghép hộp của `scripts/prelabel.py cost`.

### Mục tiêu vòng 2 của Vinh

Ở K2, R_CENTER_SHIFT phát 48 cờ E7 trên 58 hộp trong phạm vi, tức 8,28 cờ trên 10 hộp. Đề xuất kiểm độ phủ điểm ở hai phía trước khi dùng trung vị XY. Mục tiêu tối đa 40 cờ trên cùng 58 hộp (6,90 cờ trên 10 hộp) và giữ khả năng phát hiện các ca E7 xác nhận trong audit. Trạng thái chờ duyệt. Các phép đo theo phạm vi hoặc dung sai mới sẽ được báo riêng.

### Tệp QC đi kèm

- [Cờ trên prelabel L2](flags_L2_r0.csv) được tạo lại từ `r0_L2.csv` với ID CVAT. Script trả 97 cờ trên 82 hộp.
- [Cờ trên bản K2](flags_L2_r1_K2.csv) gồm 65 cờ trên 58 hộp trong phạm vi. Hai hộp ngoài 50 m nằm trong snapshot nhưng nằm ngoài phạm vi kiểm của script.
