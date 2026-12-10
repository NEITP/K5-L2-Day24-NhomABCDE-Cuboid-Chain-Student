# Guideline v1 · NhomABCDE (Day 24 · Áp dụng cho Vòng 2 & QC 5)

- **Kế thừa từ:** `ket-qua/guideline_v0.md` · **Nguồn thay đổi:** `ket-qua/cr_form.csv`
- **Phụ trách:** Nguyễn Công Quý (`Quy`) · **Áp dụng:** Dây chuyền Vòng 2 (`T/K1/K2`), Nghiệm thu `QC 5` và Đối chiếu Gold.
- **Nguyên tắc kiểm soát thay đổi:** Chỉ áp dụng các đề xuất có `trang_thai = da_duyet` (`ĐX-01`, `ĐX-02`, `ĐX-04`). Mọi đề xuất `cho_duyet` (`ĐX-03`) **không** áp dụng ở Vòng 2 (tiếp tục dùng quy tắc v0; cấm đổi quy tắc bằng miệng).

## 1. Changelog v0 → v1 (chỉ gồm đề xuất `da_duyet`)

| Mã đề xuất (`de_xuat_id`) | Rule ID ảnh hưởng | Nội dung thay đổi | Người duyệt | Trạng thái |
| :---: | :---: | --- | :---: | :---: |
| `ĐX-01` | `[R-ABCDE-06]` | Bổ sung ngưỡng định lượng phát hiện hộp ma mặt đường (`rule_ground_ghost`): hộp có `≥ 5` điểm LiDAR nhưng `≥ 85%` điểm ở `z ≤ ground_z + 0,22 m` và `p90(z - ground_z) < 0,30 m`, không thấy thân vật trên camera → gắn cờ tự động và xóa `E6` trước khi chuyền tay. | Coach | `da_duyet` |
| `ĐX-02` | `[R-ABCDE-01]` | Siết quy trình kiểm đáy cho tác giả trước khi lưu: bắt buộc kiểm tra góc nhìn Side đối chiếu vòng điểm mặt đường `4 m` và chạy cổng QC `checks.py`; mục tiêu sai số đáy `\|z - h/2 - ground_z\| ≤ 0,20 m` (khớp ngưỡng tối đa Gold; giữ ngưỡng lỗi cứng `E2 > 0,30 m`). | Coach | `da_duyet` |
| `ĐX-04` | `[R-ABCDE-03]` *(đồng bộ phạm vi `[R-ABCDE-04]`, `[R-ABCDE-06]`)* | Áp dụng **Đơn đổi yêu cầu A** của Coach (16:25): thu hẹp phạm vi ngang từ `50,0 m` xuống `√(x² + y²) ≤ 30,0 m`; siết dung sai kích thước Bảng 4.3 VF từ `±15%` xuống `±5%` cho `Car`, `Truck`, `Bus` và `±10%` cho `Pedestrian`, `Cyclist`. | Coach | `da_duyet` |

## 2. Bộ quy tắc hiện hành (v1 · `[R-ABCDE-01]`–`[R-ABCDE-06]`)

| Rule ID | Chủ đề | Quy tắc chuẩn & Tiêu chí đo được (bản v1) | Nguồn |
| --- | --- | --- | :---: |
| `[R-ABCDE-01]` | **Đáy chạm mặt đường** | Trước mọi lần lưu/chuyền tay (nhất là vật thể tầm trung/xa hoặc che khuất), kiểm tra góc nhìn Side với vòng điểm mặt đường bán kính `4 m` và chạy cổng QC `checks.py`. Mục tiêu `\|z - h/2 - ground_z\| ≤ 0,20 m` (khớp Gold); lệch `> 0,30 m` là lỗi cứng `E2`. Nâng/hạ cả hộp, không kéo riêng cạnh đáy. | `ĐX-02` |
| `[R-ABCDE-02]` | **Hướng đầu (`yaw`)** | Mũi tên hướng đầu chỉ đúng đầu vật (đối chiếu đèn pha/đèn hậu/hướng chạy trên camera). Lệch `≤ 30°` đạt; `30°–90°` là `E1` `chinh`; `> 90°` (ngược đầu) là `E1` `nang`. | Giữ v0 |
| `[R-ABCDE-03]` | **Kích thước & Tâm (Đơn A)** | Phạm vi ngang `√(x² + y²) ≤ 30,0 m`. Kích thước `(l, w, h)` theo Bảng 4.3 VF với dung sai **±5%** (`Car`: `3,61–5,565 × 1,615–2,205 × 1,33–2,205 m`; `Truck`: `1,90–16,80 × 1,425–2,73 × 0,76–4,305 m`; `Bus`: `9,50–19,425 × 2,375–3,255 × 2,85–3,675 m`) và **±10%** (`Cyclist`: `1,44–3,85 × 0,45–1,65 × 1,26–2,20 m`; `Pedestrian`: `0,27–0,99 × 0,27–0,99 × 0,81–2,145 m`). Tâm lệch cụm điểm `≤ 0,30 m` (Gold: `BEV-IoU ≥ 0,70`). | `ĐX-04` |
| `[R-ABCDE-04]` | **Che khuất & Điểm tối thiểu** | Mọi vật thể có `≥ 5` điểm LiDAR hoặc xác nhận rõ trên camera trong phạm vi v1 `√(x² + y²) ≤ 30,0 m` phải gán hộp; bật `occluded = 1` khi che khuất `≥ 15–20%`. Dưới `5` điểm không xác nhận camera → xóa hộp ma (`E6`). | `ĐX-04` |
| `[R-ABCDE-05]` | **Ranh giới lớp** | **Giữ nguyên bản v0 (chưa thay đổi ở Vòng 2, xem Mục 3):** Xe con/SUV/MPV chở khách → `Car`; bán tải/xe tải có thùng hàng (`l ≥ 5,6 m` hoặc thùng hở) → `Truck`; xe buýt dài → `Bus`. Người ngồi lái xe 2 bánh → `Cyclist`; người đứng/đi bộ cạnh xe → `Pedestrian`. | Giữ v0 |
| `[R-ABCDE-06]` | **Chồng lấn & Hộp ma mặt đường** | Chỉ giữ hộp trong phạm vi ngang `√(x² + y²) ≤ 30,0 m` (loại bỏ toàn bộ hộp `> 30,0 m` ở Vòng 2). Hai hộp chồng lấn cùng vật (`BEV-IoU > 0,30`) → xóa hộp trùng (`E6`). Cụm điểm tường/cây/biển báo không có thân vật trên camera, hoặc hộp có `≥ 5` điểm nhưng `≥ 85%` điểm nằm `≤ ground_z + 0,22 m` và `p90(z - ground_z) < 0,30 m` (`rule_ground_ghost`) → gắn cờ và xóa hộp ma (`E6`). | `ĐX-01`, `ĐX-04` |

## 3. Đề xuất đang chờ duyệt (`cho_duyet`) — KHÔNG áp dụng ở vòng 2

- **`ĐX-03` (`Rule ID: [R-ABCDE-05]` · `trang_thai = cho_duyet` · `nguoi_duyet = Coach`):**
  - *Nội dung chờ duyệt:* Phân loại ca người điều khiển xe 2 bánh dừng đèn đỏ, ngồi/kẹp yên nhưng chống chân xuống mặt đường (`Cyclist` vs `Pedestrian`), minh chứng tại `s03f15 #3023`, `s03f15 #3029` (L3) và `s01f25 #13185` (L1).
  - *Quy định áp dụng Vòng 2:* **`[R-ABCDE-05]` giữ nguyên hoàn toàn theo `guideline_v0.md`**; tác giả và người kiểm không tự ý áp dụng `ĐX-03`.
  - *Hướng dẫn cho QA (`Khoa`) tại QC 5:* Nếu hộp thuộc tình huống mơ hồ này rơi vào mẫu kiểm `qc5.csv`, bắt buộc đánh dấu **`ambiguous_pending=yes`** và ghi chú rõ mã `ĐX-03` chờ Coach phân xử.

## 4. Bảng mã lỗi tham chiếu (`E1–E8`) đồng bộ bản v1

| Mã | Tên lỗi | Ngưỡng nhận diện áp dụng Vòng 2 & QC 5 (bản v1) | Mức mặc định |
| :---: | --- | --- | :---: |
| `E1` | Sai hướng | Lệch `> 90°` (ngược đầu) = `nang`; lệch `30°–90°` = `chinh` | `nang` / `chinh` |
| `E2` | Sai đáy `z` | Lỗi cứng khi `\|z - h/2 - ground_z\| > 0,30 m` (`chinh`); tác giả siết mục tiêu `≤ 0,20 m` theo `ĐX-02` | `chinh` |
| `E3` | Sai kích thước | Dài/rộng/cao vượt Bảng 4.3 VF ngoài dung sai `±5%` (`Car`, `Truck`, `Bus`) hoặc `±10%` (`Pedestrian`, `Cyclist`) theo `ĐX-04` (Đơn A) | `chinh` |
| `E4` | Sai lớp | Nhầm lớp (`Pedestrian ↔ Cyclist` = `nang`; các cặp khác = `chinh`); giữ nguyên ranh giới `[R-ABCDE-05]` v0 | `nang` / `chinh` |
| `E5` | Thiếu vật | Bỏ sót vật đủ điều kiện trong phạm vi v1 `√(x² + y²) ≤ 30,0 m` (`ĐX-04` Đơn A) = `nang`; không gán vật ngoài `> 30,0 m` | `nang` |
| `E6` | Hộp ma | `< 5` điểm không xác nhận camera; hộp trùng `BEV-IoU > 0,30`; hộp trên tường/cây/biển báo; hoặc hộp ma mặt đường (`≥ 85%` điểm `≤ ground_z + 0,22 m` và `p90 < 0,30 m`, `rule_ground_ghost`, `ĐX-01`) | `chinh` |
| `E7` | Lệch tâm | Mắt thường lệch `> 0,30 m` so với cụm điểm; đối chiếu Gold `BEV-IoU ∈ [0,50; 0,70)` | `chinh` |
| `E8` | Sai `occluded` | Bật/tắt `occluded` sai so với ngưỡng che khuất `15–20%` | `nhe` |
