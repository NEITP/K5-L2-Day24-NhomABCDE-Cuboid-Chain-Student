# Ghi chú kiểm chéo · Vinh

## L1 · Hai lượt đã có snapshot của Tiến

Nguồn đối chiếu là [nhánh hồ sơ của Tiến tại 1da7f0c](https://github.com/NEITP/K5-L2-Day24-NhomABCDE-Cuboid-Chain-Student/tree/1da7f0c/ket-qua/snapshots). So sánh theo cặp frame và ID, không ghi thêm thay đổi hoặc suy ra mã audit chỉ từ sai khác tham số.

| Lượt | Cặp snapshot | Hộp trước / sau | Hộp thay đổi |
| --- | --- | ---: | ---: |
| K1 vòng 1 | `r1_L1_T.csv` → `r1_L1_K1.csv` | 57 / 57 | 8 |
| K2 vòng 2 | `r2_L1_K1.csv` → `r2_L1_K2.csv` | 42 / 42 | 5 |

K1 vòng 1 bật che khuất cho 5 hộp và sửa tham số hình học ở 3 hộp. K2 vòng 2 chỉnh trục z ở 5 hộp. Chạy lại cổng QC v1 cho thấy cả 42 hộp L1 K2 đạt mục tiêu đo đáy ≤0,20 m trên các điểm nền ước lượng được. [Đối chiếu từng thuộc tính thay đổi](review_delta_L1_vinh.csv)

Ca `s01f15/13236` từng được ghi chú khi xem camera vì hình dạng giống xe buýt. Bản K1 của Tiến vẫn giữ lớp hiện tại, nên ca này là nội dung có thể xem lại khi tranh luận lớp, ngoài danh sách thay đổi đã xác nhận qua snapshot.

## L5 · Chờ snapshot đầu vào

- **K2 vòng 1:** Hiện có `r1_L5_T.csv` và prelabel. Lượt Vinh cần `r1_L5_K1.csv` sau kiểm của Tiến. Đã chạy v0 trên bản T có 96 hộp và 30 cờ E7.
- **K1 vòng 2:** Cần `r2_L5_T.csv` từ Khoa để chạy Đơn A và đối chiếu ảnh, LiDAR.

## L2 · Bàn giao tác giả vòng 2

Bản `r2_L2_T.csv` có 39 hộp. Hai ID `L2R2_01` và `L2R2_02` định danh hộp mới trong CSV bàn giao ngoại tuyến. Nếu nhập vào CVAT, ghi lại ID CVAT mới trước khi ghi audit. Theo lịch vòng 2, K1 là Phong và K2 là Quý.
