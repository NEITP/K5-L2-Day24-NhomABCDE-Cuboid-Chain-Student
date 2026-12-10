# Nhật ký chuẩn bị kiểm chéo · Vinh

## L1 · Vòng 1 · Chuẩn bị lượt K1

Nguồn là `r1_L1_T.csv` từ `feat/hoso-tien` tại `d0e32b5`, có 57 hộp. Chạy profile v0 sau cập nhật QC cho 32 cờ E7. Đối chiếu trước bằng ảnh camera đã phát hiện một ca có khả năng sai lớp cần người giữ task xác nhận.

| Frame / ID | Ghi chú để kiểm trên CVAT |
| --- | --- |
| `s01f15/13236` | Hộp đang là Truck, ảnh cam01, cam03 và cam06 cho thấy đuôi xe buýt. Kiểm lại lớp Bus và chiều dài trước khi lưu. |
| `s01f05/13154`, `s01f25/13184` | Cờ trục từ bản QC cũ. Các góc camera được mở chưa cho đủ căn cứ để đổi yaw. |

Những ghi chú này đi cùng bản tác giả để kiểm trực tiếp trên task của Tiến. Snapshot K1 cần dùng ID và hình học người kiểm lưu trên CVAT.

## Các lượt chờ bản đầu vào

- **L5 K2 vòng 1:** Cần `r1_L5_K1.csv` từ lượt Tiến đã lưu. Đã chạy profile v0 trên bản tác giả L5 có 96 hộp và 30 cờ E7 sau cập nhật QC.
- **L5 K1 vòng 2:** Cần `r2_L5_T.csv` từ Khoa để kiểm theo Đơn A.
- **L1 K2 vòng 2:** Cần `r2_L1_K1.csv` sau lượt Quý.
- **L2 K1 và K2 vòng 2:** Bản `r2_L2_T.csv` hiện có 39 hộp để bàn giao. Hai ID `L2R2_01` và `L2R2_02` định danh hộp mới trong bản bàn giao ngoại tuyến. Nếu nhập vào CVAT, ghi lại ID CVAT mới trước khi ghi audit.
