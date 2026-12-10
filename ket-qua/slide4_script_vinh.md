# Slide 4 · Script QC và Đơn A

- **7 luật QC.** Vòng 2 dùng bán kính ngang 30 m, dung sai kích thước ±5% cho Car/Truck/Bus và ±10% cho Cyclist/Pedestrian. Luật hộp ma mặt đường dùng ngưỡng 5 điểm, tỷ lệ ≥85% dưới 0,22 m và p90 <0,30 m.
- **L2 vòng 1, cùng snapshot K2.** Bản sửa theo phản hồi đưa cờ từ 65 xuống 38. R_DAY giữ 10 ca được xác nhận và loại cờ nhiễu s02f35/4467. Lọc điểm dưới −4 m cho sai lệch đáy +0,033 m.
- **L2 vòng 2, bản T.** 39 hộp trên 6 frame, 38 hộp đạt mục tiêu đáy 0,20 m theo LiDAR, một hộp cần đối chiếu thêm. Có 20 cờ E7, tất cả trùng với các cờ đã được người kiểm đánh giá là nhầm trên bản trước.
- **L3 vòng 2 chạy chéo.** Profile v1 kiểm 49 hộp mỗi bản, trả 12 cờ ở T, 11 ở K1 và 11 ở K2.
- **Recall và precision chính thức.** Cần audit có dữ liệu và đủ các bản trước kiểm T/K1 của nhóm. Demo tổng hợp dùng để kiểm thử cách chạy.

## Kết quả từ audit thực tế mới nhất

| Phạm vi | Recall | Precision tối thiểu |
| --- | ---: | ---: |
| Vòng 1 · L3 và L4 | 4/15 = 26,7% | 4/122 = 3,3% |
| Vòng 2 · L3 | 0/2 = 0% | 0/23 = 0% |

R_DAY khớp cả 3 lỗi đáy đã ghi trong audit vòng 1. Vòng 2 còn bỏ sót một ca E7 vì trung điểm phân vị đo 0,299 m và một ca E8 cần đối chiếu ảnh. Số liệu chỉ dùng cho phạm vi đã có audit và bản T/K1.
