# Ghi chú kiểm chéo · Vinh

## L1 · Hai lượt đã có snapshot của Tiến

Nguồn đối chiếu là [nhánh hồ sơ của Tiến tại 1da7f0c](https://github.com/NEITP/K5-L2-Day24-NhomABCDE-Cuboid-Chain-Student/tree/1da7f0c/ket-qua/snapshots). So sánh theo cặp frame và ID, không ghi thêm thay đổi hoặc suy ra mã audit chỉ từ sai khác tham số.

| Lượt | Cặp snapshot | Hộp trước / sau | Hộp thay đổi |
| --- | --- | ---: | ---: |
| K1 vòng 1 | `r1_L1_T.csv` → `r1_L1_K1.csv` | 57 / 57 | 8 |
| K2 vòng 2 | `r2_L1_K1.csv` → `r2_L1_K2.csv` | 42 / 42 | 5 |

K1 vòng 1 bật che khuất cho 5 hộp và sửa tham số hình học ở 3 hộp. K2 vòng 2 chỉnh trục z ở 5 hộp. Chạy lại cổng QC v1 cho thấy cả 42 hộp L1 K2 đạt mục tiêu đo đáy ≤0,20 m trên các điểm nền ước lượng được. [Đối chiếu từng thuộc tính thay đổi](review_delta_L1_vinh.csv)

Ca `s01f15/13236` từng được ghi chú khi xem camera vì hình dạng giống xe buýt. Bản K1 của Tiến vẫn giữ lớp hiện tại, nên ca này là nội dung có thể xem lại khi tranh luận lớp, ngoài danh sách thay đổi đã xác nhận qua snapshot.

## L5 · Các lượt trên nhánh Khoa

[Đối chiếu từng trường](review_delta_L5_vinh.csv) theo cặp frame và ID tại commit 5b2a469. Các ID p1, p2… có thể lặp lại trên các frame khác nhau.

| Lượt được phân công | Bản trước → sau | Thay đổi | QC sau lượt |
| --- | --- | --- | --- |
| K2 vòng 1 | K1 → K2, 96 hộp | s05f05/p11 tăng z 0,210 m và s05f15/p17 tăng z 0,279 m | 28 cờ, 87 hộp đo được đáy, 9 chưa đo được |
| K1 vòng 2 | T → K1, 46 hộp | s05f45/p4 và p11 chuyển occluded từ 0 sang 1 | 10 cờ, 44 hộp đo được đáy, 2 chưa đo được |

Hai thay đổi ở s05f45 không có cờ E8 trên T. Nhật ký tổng hợp hiện chưa có dòng L5. Các chênh lệch trong CSV là bằng chứng thay đổi để Phong kiểm tra, chưa đủ để suy ra nguồn lỗi và mức độ.

## L2 · Bàn giao vòng 2

[Xem nguồn hai lượt ngoại tuyến, các ID cần đối chiếu và trạng thái xác nhận](snapshots/README.md).
