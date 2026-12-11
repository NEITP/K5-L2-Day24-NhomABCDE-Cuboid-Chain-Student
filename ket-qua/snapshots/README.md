# L2 vòng 2 · Hai bản kiểm ngoại tuyến

**Chờ Phong và Quý xác nhận trên CVAT.** Hai CSV K1 và K2 là các bản đề xuất được xử lý ngoại tuyến bằng công cụ hỗ trợ AI trên dữ liệu VF và kết quả QC5. Chưa có bản xuất CVAT của hai người kiểm vòng 2. Tên tệp thể hiện vị trí trong quy trình. Nhóm vẫn giữ **Hold** và cần đối chiếu trước khi khóa v1.

| Bản | Hộp | Thay đổi so với bản trước | Tổng hộp có che khuất | Cờ E7 |
| --- | ---: | --- | ---: | ---: |
| [T](r2_L2_T.csv) | 39 | Bản tác giả ngoại tuyến, mốc 0e8d27f | 1 | 20 |
| [K1](r2_L2_K1.csv) | 39 | Bật che khuất cho 8 hộp có E8 trong [QC5](../qc5.csv) | 9 | 13 |
| [K2](r2_L2_K2.csv) | 39 | Đề xuất bật thêm 9 hộp sau đối chiếu camera và LiDAR | 18 | 8 |

Cả ba bản có cùng 6 frame, ID, lớp, tọa độ, kích thước và yaw. [Đối chiếu 17 thay đổi](../review_delta_L2_r2_offline.csv) ghi mã QC hoặc góc camera và số điểm trong từng hộp. Các ca quan sát thêm cần xác nhận mức che khuất theo R-ABCDE-04. Các thay đổi này không được tự ghi thành lỗi do Phong hoặc Quý phát hiện.

Khi duyệt, đối chiếu hai ID ngoại tuyến L2R2_01 và L2R2_02 với ID do CVAT cấp. Kiểm tra riêng đáy s02f05/4395 vì dải điểm nền chưa đủ tin cậy. Xuất lại từng lượt trên Task 39, đối chiếu [cờ còn lại](../flags_r2_L2_K2.csv), cập nhật audit rồi chạy lại [phép đo](../script_report.md). Mẫu QC5 của L2 trước đó lấy trên T nên cần kiểm lại với bản K2 đã duyệt.
