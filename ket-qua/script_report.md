# Báo cáo kiểm lỗi cuboid · Day 24 · L2

**Phụ trách script** Vinh
**Mã nguồn** `ket-qua/checks.py`
**Công cụ đo** `scripts/script_eval.py`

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

Cổng QC tạo **20 cờ E7**. Cả 20 ID nằm trong nhóm cờ E7 được báo nhầm ở vòng 1. Trong [bảng kiểm đáy](ground_r2_L2_T.csv), 38 hộp có sai lệch đáy ≤0,20 m, riêng `s02f05/4395` thiếu dải điểm nền ở góc Side nên chưa đo được tin cậy. Đã ghi che khuất cho người đi bộ mới theo ảnh quan sát. Danh sách ID của 21 ca che khuất từ phản hồi vòng 1 còn cần bản xuất của người kiểm để đối chiếu.

Chạy profile v1 trên ba bản vòng 2 của L3 ở commit `0099110` được 49 hộp mỗi bản và lần lượt 12, 11, 11 cờ ở T, K1, K2. Đây là số vận hành QC. Nhánh audit hiện chưa đủ dữ liệu để tính recall và precision chính thức trên toàn nhóm.

[Cờ L2 vòng 2](flags_r2_L2_T.csv) · [Ghi chú kiểm chéo](ghi_chu_kiem_cheo_vinh.md) · [Nội dung slide 4](slide4_script_vinh.md). Các lượt K1/K2 cần bản xuất từ đúng người giữ task. Đã chạy 22 kiểm thử, gồm kiểm phạm vi 30 m, dung sai theo lớp và điều kiện hộp ma.

## Đo phần có đủ dữ liệu thật từ các nhánh nhóm

Đã dùng bản trước sửa T/K1 với audit đúng phần việc và đúng lượt trong lịch của Tiến tại `1da7f0c`. Vòng 1 dùng `v0`. Vòng 2 dùng `v1`.

| Phạm vi đã chạy | Audit so được | Cờ duy nhất | Cờ khớp | Recall | Precision tối thiểu |
| --- | ---: | ---: | ---: | ---: | ---: |
| Vòng 1 · L3, L4 | 15 | 122 | 4 | 4/15 = 26,7% | 4/122 = 3,3% |
| Vòng 2 · L3 | 2 | 23 | 0 | 0/2 = 0% | 0/23 = 0% |

Nguồn là audit và snapshot L3 trên nhánh Quý tại `630819c`, cùng audit và snapshot L4 vòng 1 trên nhánh Phong tại `e3df6c7`. Tất cả 17 dòng audit trong phép đo nối được với ID của snapshot trước sửa. Các cờ ngoài audit cần đối chiếu thêm trước khi xem là cờ nhầm.

- **R_DAY** khớp 3/3 ca đáy được ghi trong audit vòng 1. Trong 4 cờ của luật có 3 cờ khớp, precision tối thiểu 75%.
- **R_CENTER_SHIFT** khớp một ca L4 `s04f05/4857` ở vòng 1. Vòng 2 bỏ sót `s03f15/3021`: audit xác nhận lệch tâm 0,340 m, còn phép đo bằng trung điểm phân vị trên điểm trong hộp cho 0,299 m, sát dưới ngưỡng 0,30 m.
- **R_GROUND_GHOST v0** bỏ sót hộp ma `s03f35/3044` có 11 điểm vì yêu cầu ít nhất 12 điểm. Đơn A loại hộp này ở vòng 2 theo khoảng cách 41 m. Trường hợp E8 ở L3 vòng 2 cần ảnh camera vì script hiện chưa có luật đo che khuất.

[Kết quả vòng 1](script_eval_r1_phan_du_lieu.json) · [Kết quả vòng 2](script_eval_r2_phan_du_lieu.json). Đây là kết quả trên phần đã có audit, chưa phải phép đo toàn nhóm.

Đã xác minh hai bản L1 của Vinh trên nhánh Tiến tại `1da7f0c`: K1 vòng 1 có 8 hộp được chỉnh và K2 vòng 2 có 5 hộp chỉnh z. [Đối chiếu thay đổi L1](review_delta_L1_vinh.csv)
