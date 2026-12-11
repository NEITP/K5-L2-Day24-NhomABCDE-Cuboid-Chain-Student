# Báo cáo đối chiếu Gold ẩn (T8) · NhomABCDE

- **Bộ snapshot v1 đối chiếu:** `ket-qua/snapshots/r2_L{1..5}_K2.csv` (đã khóa trên `main`: `L1 = 42`, `L2 = 39` *(K1/K2 ngoại tuyến chờ xác nhận)*, `L3 = 49`, `L4 = 42`, `L5 = 46` hộp `≤ 30,0 m` — đủ **35/35** tệp snapshot, tổng **`218` hộp** trong `≤ 30,0 m`).
- **Quy định trung thực dữ liệu:** Nhóm không dùng hay tự điền số Gold ngoài buổi. Các ô F1/TP/FP/FN theo lớp giữ nguyên trạng thái chờ bảng chiếu của Coach tại T8; toàn bộ số liệu chất lượng nội bộ, nhật ký audit (`43` dòng r1, `5` dòng r2), QC 5 (`64` hộp, `6` frame) và chuyển tiếp lượt chuyền dưới đây được tính từ dữ liệu thật của nhóm.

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
| Sai số đáy (m) | `L1`: max `0,139 m`; `L2_T`: `38/39` hộp `≤ 0,20 m`; `L3`: `0/49` lỗi `E2` | *(chờ bảng Coach)* | Trung bình `≤ 0,20 m` |
| Sai số kích thước (Đơn A) | `L1`: `0/42`, `L3`: `0/49` vi phạm `±5%/±10%`; QC 5: `3/64` (`4,69%`) lỗi chính | *(chờ bảng Coach)* | Trung bình `≤ 15%` |
| Bỏ sót vật `E5` (quét frame) | `0/6` frame có E5 xác minh (`0` E5 nặng `≤ 30 m`) | *(chờ bảng Coach)* | Không bỏ sót vật |

## 3. Phân tích chuyển tiếp giữa các lượt (`T → K1 → K2`) từ audit & snapshot thật

| Phạm vi / Cặp lượt | Số hộp đầu → cuối | Biến động & lỗi xác nhận từ dữ liệu thật |
| --- | :---: | --- |
| Toàn nhóm Vòng 1 (`r0 → r1_T → r1_K1 → r1_K2`) | `401 → 357 → 354 → 348` | `audit_log_r1.csv` ghi `43` lỗi (`100%` có bằng chứng): gồm `1` ca gây thêm từ `K1` (`nguon_loi=K1`), `11/144` lỗi lớn (`E1/E2/E6`) tại `L3+L4`. |
| Toàn nhóm Vòng 2 (`r1_K2 → r2_T → r2_K2` · Đơn A) | `348 → 218` (`≤ 30 m`) | `audit_log_r2.csv` còn `5` lỗi (`0` gây thêm `K1`, `0/5` lỗi bị script cờ vì cổng QC đã chặn `E2/E6` ngay ở lượt `T`); lỗi/10 hộp `L3+L4` giảm `56,1%` (`1,250 → 0,549`). |
| Riêng phần việc `L1` (`r0 → r1_T → r1_K2 → r2_K2`) | `85 → 57 → 57 → 42` | `r0 → r1_T`: xóa `31`, sửa `10`, thêm `3`; `K1/K2 r1`: siết `#13196`, `#13232`, hạ `6` đáy; `V2`: loại `15` hộp `> 30 m`, kéo `max|đáy|` xuống `0,139 m`. |

*(Cột "Bắt thật / Gây thêm / Bỏ lọt" so với Gold sẽ cập nhật ngay khi Coach chiếu bảng `chuyen_tiep_theo_gold`.)*

## 4. Ba nhận xét có số liệu (theo yêu cầu T8)

1. **Lỗi còn cần lưu ý sau v1:** Trên mẫu nghiệm thu QC 5 gồm `64` hộp (`12–14` hộp/phần việc), nhóm đạt **`0/64` lỗi nặng** và **`0/6` frame có `E5`**, nhưng vẫn còn **`3/64` (`4,69%`, CI Wilson 95%: `1,6–12,9%`) lỗi chính**, `13/64` lỗi nhẹ `E8` (`occluded`) và **`2/64` ca chờ phân xử `ĐX-03`** (`s03f15 #3023`, `#3029`). Trong `audit_log_r2.csv`, `3/5` (`60%`) lỗi còn lọt sang K1/K2 là `E8` (`occluded`) và `1/5` là `E7` sát ngưỡng (`#3021` đo `0,299 m` ngay sát `0,30 m`) — cho thấy cổng QC LiDAR chặn rất tốt `E2/E6` (`0/5` lọt) nhưng **thuộc tính `occluded` (`E8`) và `E7` sát ngưỡng** vẫn phải kiểm bằng mắt + camera.
2. **Thao tác kiểm dễ gây thêm lỗi (đúng → sai) & cách phòng tránh:** Nhật ký vòng 1 ghi nhận `1` ca lỗi do `K1` gây thêm (`nguon_loi = K1`) và vòng 2 đã kéo về `0` ca. Hai thao tác dễ biến hộp đúng thành sai nhất trong buổi là: (a) **dịch tâm hộp mù quáng theo cờ `R_CENTER_SHIFT`** (trên L2, `48/48` cờ `R_CENTER_SHIFT` ban đầu là cờ nhầm do LiDAR chỉ thấy mặt xe hướng cảm biến; trên `script_eval_r1`, `R_CENTER_SHIFT` phát `118` cờ nhưng chỉ khớp `1` lỗi audit), và (b) **kéo riêng cạnh đáy thay vì nâng/hạ nguyên khung ở góc Side**, làm méo chiều cao `h` vượt dung sai `±5%` của Đơn A. *Cách phòng:* luôn đối chiếu 2 biên xe + camera trước khi dịch tâm, chỉ kéo trong lòng hộp ở view Side và chạy `checks.py` trước mỗi lần chuyền tay.
3. **Bẫy đồng thuận sai từ pre-label (ai cũng giữ nguyên nhưng vẫn có thể sai):** Toàn nhóm giữ nguyên `128/218` hộp (`58,7%`) từ pre-label `r0` (riêng L1 giữ `31/42 = 73,8%`; trên L2, cả 3 bản vòng 1 `r1_L2_T = r1_L2_K1 = r1_L2_K2` trùng nhau `60/60` hộp = `100%` nhưng phản hồi thực tế vẫn phát hiện `2` ca `E5` nặng ở `s02f35` tại `21,3 m` & `27,6 m`, `1` ca ngược đầu `E1` ở `s02f05 #4395` xoay `265° → 85°` và `2` hộp ma `#4466`, `#4449`). Kết quả này chứng minh **đồng thuận cao giữa 3 lượt không đồng nghĩa đúng với Gold** — bắt buộc duy trì bước quét frame độc lập (QC 5) và soát ảnh camera kiểm hướng đầu xe ở lượt K2.
