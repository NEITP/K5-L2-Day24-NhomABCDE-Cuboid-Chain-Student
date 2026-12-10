# Day 24 · Diễn tập vòng 2 trong điều kiện lý tưởng

Ví dụ tái tạo dùng LiDAR và hộp tổng hợp. Có 5 phần việc, 30 frame và 90 hộp tham chiếu. Mỗi frame có một Car, một Truck và một Bus. Mặt nền phẳng, các vật tách nhau, có điểm LiDAR dày và không che khuất. Phạm vi kiểm 50 m.

Mỗi phần việc có 3 ca cài có đáp án biết trước. E2 tăng đáy hộp thêm 0,50 m. E3 tăng chiều cao Truck lên 5,30 m. E6 chèn hộp vào vùng trống. Trong kịch bản, K1 sửa cả 15 ca, rồi K2 đối chiếu tất cả hộp với đáp án tổng hợp.

| Số liệu chạy script trên dữ liệu tổng hợp | Kết quả |
| --- | ---: |
| Recall theo audit | 15/15 = 100% |
| Precision tối thiểu theo audit | 15/15 = 100% |
| Hộp K2 khớp toàn bộ trường trong đáp án | 90/90 |
| Mẫu QC5 / frame đối chiếu | 60 hộp / 30 frame |

Chỉ số phản ánh bộ kiểm thử với lỗi E2, E3 và E6. Kết quả chính thức trên Data-VF cần audit và đối chiếu Gold của lớp.

## Chạy lại từ gốc repo

Dùng Python có NumPy, rồi chọn đường dẫn đầu ra mới.

```powershell
python .\demo\day24-vong2-mo-phong\run_fixture.py --out .\local\day24-vong2-mo-phong
```

Script gọi `ket-qua/checks.py` và `scripts/script_eval.py` với profile `v0` để giữ điều kiện 50 m của bài mô phỏng. Đầu ra chứa 15 CSV, bộ đáp án tổng hợp, audit, cờ, số liệu và mẫu QC5. Điểm LiDAR được dựng trong thư mục tạm khi chạy.
