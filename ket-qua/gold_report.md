# Báo cáo đối chiếu Gold ẩn (T8) · NhomABCDE

- **Bộ snapshot v1 đối chiếu:** `ket-qua/snapshots/r2_L{1..5}_K2.csv` (đủ **35/35** tệp trên `main`: `L1 = 42`, `L2 = 39` *(K1/K2 ngoại tuyến chờ xác nhận CVAT)*, `L3 = 49`, `L4 = 42`, `L5 = 46` hộp `≤ 30,0 m`, tổng **`218` hộp**).
- **Quy định trung thực dữ liệu:** Nhóm không dùng hay tự điền số Gold ngoài buổi. Các ô F1/TP/FP/FN theo lớp giữ nguyên trạng thái chờ bảng chiếu của Coach tại T8; toàn bộ số liệu chất lượng nội bộ, nhật ký audit (`58` dòng r1 đủ 5/5 phần việc, `13` dòng r2), QC 5 (`64` hộp, `6` frame) và chuyển tiếp lượt chuyền dưới đây được tính trực tiếp từ dữ liệu thật của nhóm.

## 1. Kết quả đối chiếu Gold theo lớp (ghi từ bảng Coach chiếu ở T8)

| Lớp | Số hộp Gold | TP (BEV-IoU ≥ 0,50) | FP | FN | Precision | Recall | F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Car | *(chờ bảng Coach)* | — | — | — | — | — | — |
| Truck | *(chờ bảng Coach)* | — | — | — | — | — | — |
| Bus | *(chờ bảng Coach)* | — | — | — | — | — | — |
| Cyclist | *(chờ bảng Coach)* | — | — | — | — | — | — |
| Pedestrian | *(chờ bảng Coach)* | — | — | — | — | — | — |
| **Tổng / F1 trọng số** | *(chờ bảng Coach)* | — | — | — | — | — | *(chờ bảng Coach)* |

## 2. Chỉ số hình học & kiểm chứng nội bộ toàn nhóm trên bản v1 (`218` hộp `≤ 30 m`)

| Chỉ số | Kết quả kiểm chứng nội bộ (`checks.py` + `QC 5`) | Bảng Gold Coach chiếu | Ngưỡng đạt tối đa (Rubric) |
| --- | --- | --- | --- |
| Số ca ngược đầu (`yaw > 90°`) | `0` lỗi nặng trong mẫu `64` hộp QC 5; `0` cờ `R_YAW_ALIGN` trên v1 | *(chờ bảng Coach)* | `0` ca (4đ) |
| Sai số đáy (m) | `L1`: max `0,139 m`; `L2_T`: `38/39` hộp `≤ 0,20 m`; `L3/L5`: `0` lỗi `E2`; `L4`: 2 hộp sát ngưỡng `0,22–0,27 m` | *(chờ bảng Coach)* | Trung bình `≤ 0,20 m` |
| Sai số kích thước (Đơn A) | `L1/L3/L5`: `0` vi phạm `±5%/±10%`; QC 5: `3/64` (`4,69%`) lỗi chính tập trung ở `L4` (`#4852`, `#4887`, `#4922`) | *(chờ bảng Coach)* | Trung bình `≤ 15%` |
| Bỏ sót vật `E5` (quét frame) | `0/6` frame có E5 xác minh (`0` E5 nặng `≤ 30 m`) | *(chờ bảng Coach)* | Không bỏ sót vật |

## 3. Phân tích chuyển tiếp giữa các lượt (`T → K1 → K2`) từ audit & snapshot thật

| Phạm vi / Cặp lượt | Số hộp đầu → cuối | Biến động & lỗi xác nhận từ dữ liệu thật |
| --- | :---: | --- |
| Toàn nhóm Vòng 1 (`r0 → r1_T → r1_K1 → r1_K2`) | `401 → 357 → 354 → 348` | `audit_log_r1.csv` ghi `58` lỗi (`100%` có bằng chứng, phủ đủ `L1–L5`): gồm `45` lỗi nguồn `T` (`1,261`/10 hộp), `12` lỗi `PL` và `1` ca gây thêm từ `K1` (`nguon_loi=K1`, `L4 #4858`). |
| Toàn nhóm Vòng 2 (`r1_K2 → r2_T → r2_K2` · Đơn A) | `348 → 218` (`≤ 30 m`) | `audit_log_r2.csv` còn `13` lỗi trên `L1, L3, L4, L5` (`0` gây thêm `K1`, `0/13` bị script cờ vì cổng QC chặn sạch `E2/E6` ngay ở lượt `T`); lỗi hình học lớn `E1/E2/E6` trên `L1+L3+L4+L5` giảm từ `20/297` về **`0/179`**. |
| Riêng phần việc `L1` (`r0 → r1_T → r1_K2 → r2_K2`) | `85 → 57 → 57 → 42` | `r0 → r1_T`: xóa `31`, sửa `10`, thêm `3`; V1 K1/K2 sửa `13` hộp (`6 E2`, `2 E3`, `5 E8`); V2 loại `15` hộp `> 30 m`, `0` lỗi `E2/E3`, kéo `max|đáy|` xuống `0,139 m` (`6` ca `E8` do K1 bật). |

*(Cột "Bắt thật / Gây thêm / Bỏ lọt" so với Gold sẽ cập nhật ngay khi Coach chiếu bảng `chuyen_tiep_theo_gold`.)*

## 4. Ba nhận xét có số liệu (theo yêu cầu T8)

1. **Lỗi còn cần lưu ý sau v1:** Trên mẫu nghiệm thu QC 5 gồm `64` hộp (`12–14` hộp/phần việc, khớp bộ `r2_L{1..5}_K2.csv`), nhóm đạt **`0/64` lỗi nặng** và **`0/6` frame có `E5`**, nhưng vẫn còn **`3/64` (`4,69%`, CI Wilson 95%: `1,6–12,9%`) lỗi chính** (đều ở `L4`: `#4852` E7 cụt mũi `l=3,80 m`, `#4887` & `#4922` E3 cắt nóc `h=1,60/1,40 m`), **`5/64` lỗi nhẹ `E8`** (`L1: 2`, `L4: 3`) và **`2/64` ca chờ phân xử `ĐX-03`** (`s03f15 #3023`, `#3029`). Trong `audit_log_r2.csv`, **`11/13` (`84,6%`)** lỗi còn lọt sang K1/K2 là `E8` (`occluded`) — cho thấy cổng QC LiDAR chặn rất tốt `E2/E6` (`0/13` lọt) nhưng **thuộc tính `occluded` (`E8`) và cắt nóc/cụt mũi trong giới hạn lớp (`E3/E7`)** vẫn phải kiểm bằng mắt kết hợp 7 camera.
2. **Thao tác kiểm dễ gây thêm lỗi (đúng → sai) & cách phòng tránh:** Nhật ký vòng 1 ghi nhận `1` ca lỗi do `K1` gây thêm (`nguon_loi = K1`, `L4 #4858` nới `w=2,38 m`, `h=1,96 m`) và vòng 2 đã kéo về **`0` ca**. Hai thao tác dễ biến hộp đúng thành sai nhất trong buổi là: (a) **dịch tâm hộp mù quáng theo cờ `R_CENTER_SHIFT`** (trên `script_eval_r1`, `R_CENTER_SHIFT` phát `287` cờ nhưng chỉ khớp `1` lỗi thật; trên `script_eval_r2` phát `179` cờ với `0` khớp do LiDAR chỉ thấy 1 mặt xe hướng cảm biến), và (b) **kéo riêng cạnh đáy thay vì nâng/hạ nguyên khung ở góc Side**, làm méo chiều cao `h` gây cắt nóc như `L4 #4887`, `#4922`. *Cách phòng:* luôn đối chiếu 2 biên xe + camera trước khi dịch tâm, chỉ kéo trong lòng hộp ở view Side và chạy `checks.py` trước mỗi lần chuyền tay.
3. **Bẫy đồng thuận sai từ pre-label (ai cũng giữ nguyên nhưng vẫn có thể sai):** Toàn nhóm giữ nguyên **`128/218` hộp (`58,7%`)** từ pre-label `r0` (riêng `L1` giữ `31/42 = 73,8%`; trên `L2`, cả 3 bản vòng 1 `r1_L2_T = r1_L2_K1 = r1_L2_K2` trùng nhau `60/60` hộp = `100%` nhưng phản hồi thực tế vẫn phát hiện `2` ca `E5` nặng ở `s02f35` tại `21,3 m` & `27,6 m`, `1` ca ngược đầu `E1` ở `s02f05 #4395` xoay `265° → 85°` và `2` hộp ma `#4466`, `#4449`). Kết quả này chứng minh **đồng thuận cao giữa 3 lượt không đồng nghĩa đúng với Gold** — bắt buộc duy trì bước quét frame độc lập (QC 5) và soát ảnh camera kiểm hướng đầu xe ở lượt K2.
