# Báo cáo đối chiếu Gold ẩn (T8) · NhomABCDE

- **Bộ snapshot v1 đối chiếu:** `ket-qua/snapshots/r2_L{1..5}_K2.csv` (cùng bộ khóa cho QC 5; trên `feat/hoso-tien` đã khóa `r2_L1_K2.csv` gồm **42 cuboid** trong `≤ 30,0 m`, trên `feat/guideline-quy` đã khóa `r2_L3_K2.csv` gồm **49 cuboid** trong `≤ 30,0 m`).
- **Quy định trung thực dữ liệu:** Nhóm không sử dụng hay tự điền số Gold ngoài buổi. Các ô F1/TP/FP/FN bên dưới ghi đúng từ bảng chiếu của Coach tại T8; các số đo nội bộ (`r0 → r1 → r2`, sai số đáy LiDAR và chuyển tiếp lượt chuyền) tính trực tiếp từ bộ snapshot thật của nhóm.

## 1. Kết quả đối chiếu Gold theo lớp (ghi từ bảng Coach chiếu ở T8)

| Lớp | Số hộp Gold | TP (BEV-IoU ≥ 0,50) | FP | FN | Precision | Recall | F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Car | *(chờ bảng Coach)* | — | — | — | — | — | — |
| Truck | *(chờ bảng Coach)* | — | — | — | — | — | — |
| Bus | *(chờ bảng Coach)* | — | — | — | — | — | — |
| Cyclist | *(chờ bảng Coach)* | — | — | — | — | — | — |
| Pedestrian | *(chờ bảng Coach)* | — | — | — | — | — | — |
| **Tổng / F1 trọng số** | *(chờ bảng Coach)* | — | — | — | — | — | *(chờ bảng Coach)* |

## 2. Chỉ số hình học & kiểm chứng LiDAR trên bộ v1 đã khóa (`L1`: 42 hộp `≤ 30 m`)

| Chỉ số | Đo nội bộ trên `r2_L1_K2.csv` (LiDAR VF) | Bảng Gold Coach chiếu | Ngưỡng đạt tối đa (Rubric) |
| --- | --- | --- | --- |
| Số ca ngược đầu (`yaw > 90°`) | `0` ca cờ `R_YAW_ALIGN` (đối chiếu camera) | *(chờ bảng Coach)* | `0` ca (4đ) |
| Sai số đáy trung bình / lớn nhất (m) | Max `0,139 m` (100% hộp `≤ 0,20 m` theo `ĐX-02`) | *(chờ bảng Coach)* | Trung bình `≤ 0,20 m` |
| Vi phạm kích thước Bảng 4.3 (Đơn A) | `0/42` hộp (`0%`, đạt `±5%` & `±10%`) | *(chờ bảng Coach)* | Trung bình `≤ 15%` |
| Số cặp ghép bị `E7` (`BEV-IoU ∈ [0,50; 0,70)`) | `22/42` cờ `R_CENTER_SHIFT` (do LiDAR thấy 1 mặt) | *(chờ bảng Coach)* | Càng thấp càng tốt |

## 3. Phân tích chuyển tiếp giữa các lượt trên phần việc `L1` (từ snapshot thật)

| Cặp lượt (L1) | Số hộp đầu → cuối | Số hộp được chỉnh sửa / tinh chỉnh | Ghi nhận chính từ dữ liệu |
| --- | :---: | ---: | --- |
| `r0 → r1_T` (Tác giả Tien) | `85 → 57` | Xóa `31`, thêm `3`, sửa `10` (`chi_phi_sua = 17,3`) | Loại hộp ma `E6`, đổi `s01f15 #13236` `Car → Truck`, sửa `10/10` lỗi đáy `E2 > 0,30 m` |
| `r1_T → r1_K1` (K1 Vinh) | `57 → 57` | Chỉnh hình học `3` hộp + bật `occluded` `5` hộp | Siết `s01f35 #13196` (`l: 5,799→5,15 m`), nới `s01f55 #13232`, hạ đáy `#13237` |
| `r1_K1 → r1_K2` (K2 Quy) | `57 → 57` | Tinh chỉnh đáy `5` hộp (`#13228, #13225, #13158, #13183, #13195`) | Kéo toàn bộ 57/57 hộp về sai số đáy `≤ 0,186 m` (`≤ 0,20 m`) |
| `r1_K2 → r2_T` (Tác giả Tien · Đơn A) | `57 → 42` | Loại `15` hộp `> 30,0 m` (`26,3%`) | Đạt `0` hộp ngoài phạm vi Đơn A (`ĐX-04`) |
| `r2_T → r2_K1 → r2_K2` (K1 Quy, K2 Vinh) | `42 → 42` | Bật `occluded` `6` hộp + tinh chỉnh đáy `5` hộp (`#13188, #13193, #13202, #13223, #13226`) | Kéo `max|bottom - ground|` xuống `0,139 m`, giảm cờ `R_CENTER_SHIFT` `27 → 22` |

*(Cột "Bắt thật / Gây thêm / Bỏ lọt" so với Gold sẽ cập nhật ngay khi Coach chiếu bảng `chuyen_tiep_theo_gold`.)*

## 4. Ba nhận xét có số liệu (theo yêu cầu T8)

1. **Lỗi còn cần lưu ý sau v1:** Dù `r2_L1_K2.csv` (42 hộp) và `r2_L3_K2.csv` (49 hộp) đều đạt `0` cờ lỗi cứng (`E1/E2/E3/E6`) và `100%` hộp đạt sai số đáy `≤ 0,20 m` (L1 `max = 0,139 m`), nhóm vẫn ghi nhận `22/42` hộp L1 (`52,4%`) và `26/58` hộp L2 (`44,8%`) bị `R_CENTER_SHIFT` gắn cờ do điểm LiDAR chỉ phản xạ mặt gần cảm biến, cùng `3` ca ranh giới `Cyclist/Pedestrian` đang chờ phân xử (`ĐX-03`, gồm `s03f15 #3023`, `#3029` và `s01f25 #13185`). Đây là 2 nguồn dễ gây `E7` (`BEV-IoU ∈ [0,50; 0,70)`) hoặc `E4` khi đối chiếu Gold.
2. **Thao tác kiểm dễ gây thêm lỗi (đúng → sai) & cách phòng tránh:** Hai thao tác rủi ro cao nhất quan sát được trong buổi là: (a) **dịch tâm hộp theo `R_CENTER_SHIFT` mà không nhìn camera/kích thước chuẩn** (trên L2, `48/48` cờ `R_CENTER_SHIFT` ban đầu được người kiểm xác nhận là cờ nhầm; nếu K1 tự ý dịch tâm vào cụm điểm 1 phía sẽ làm tụt `BEV-IoU` xuống `< 0,70`), và (b) **kéo riêng cạnh đáy thay vì nâng/hạ cả hộp ở view Side**, làm biến dạng chiều cao `h` vượt ngưỡng siết `±5%` của Đơn A. *Cách phòng:* luôn đối chiếu 2 biên thân xe + ảnh camera trước khi dịch tâm, và luôn kéo trong lòng hộp ở view Side để giữ nguyên `h`.
3. **Bẫy đồng thuận sai từ pre-label (ai cũng giữ nguyên nhưng vẫn có nguy cơ sai):** Trên L1 có `42/57` hộp ở vòng 1 (`73,7%`) và `31/42` hộp ở vòng 2 (`73,8%`) được giữ nguyên từ `r0` PointPillars; trên L2 thậm chí cả 3 bản `r1_L2_T = r1_L2_K1 = r1_L2_K2` trùng nhau `60/60` hộp (`100%`) trong khi phản hồi sau đó vẫn phát hiện tới `2` ca `E5` nặng (`s02f35`: `21,3 m` và `27,6 m`), `1` ca `E1` ngược đầu (`s02f05 #4395`: `265° → 85°`) và `2` hộp ma/trống (`s02f15 #4466`, `#4449`). Điều này chứng minh **đồng thuận cao (IAA cao / không có dòng audit) chỉ đo mức giống nhau giữa các lượt, không đảm bảo độ đúng so với Gold** — bắt buộc phải có bước quét frame độc lập (QC 5) và soi camera kiểm đầu/đuôi ở lượt K2.
