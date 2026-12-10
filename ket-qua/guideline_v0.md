# Guideline v0 · NhomABCDE (Day 24 · Dây chuyền cuboid)

**Phạm vi:** Data-VF, 5 lớp (`Car`, `Truck`, `Bus`, `Cyclist`, `Pedestrian`), cuboid **Shape** (`rx = ry = 0`), bán kính `√(x² + y²) ≤ 50,0 m`. **Phụ trách:** Nguyễn Công Quý (`Quy`) · **Áp dụng:** Vòng 1 · *Mọi thay đổi qua `cr_form.csv`.*

## 1. Quy tắc đo được (`[R-ABCDE-01]`–`[R-ABCDE-06]`)

| Rule ID | Chủ đề | Quy tắc chuẩn & Tiêu chí đo được |
| --- | --- | --- |
| `[R-ABCDE-01]` | **Đáy `z`** | Đáy hộp (`z - h/2`) sát mặt đường lân cận; khoảng hở/chìm `\|z - h/2 - ground_z\| ≤ 0,30 m` (nâng/hạ cả hộp ở góc Side, không kéo riêng đáy). |
| `[R-ABCDE-02]` | **Hướng** | Mũi tên `yaw` chỉ đúng đầu vật (đối chiếu đèn pha/đèn hậu trên camera). Lệch `≤ 30°` đạt; `30°–90°` = `E1` `chinh`; `> 90°` (ngược đầu) = `E1` `nang`. |
| `[R-ABCDE-03]` | **Cỡ & Tâm** | `(l,w,h)` theo Bảng 4.3 VF, dung sai `±15%` (`Car` `3,8–5,3×1,7–2,1×1,4–2,1`; `Truck` `2,0–16,0×1,5–2,6×0,8–4,1`; `Bus` `10,0–18,5×2,5–3,1×3,0–3,5`; `Cyclist` `1,6–3,5×0,5–1,5×1,4–2,0`; `Pedestrian` `0,3–0,9×0,3–0,9×0,9–1,95 m`). Tâm lệch cụm điểm `≤ 0,30 m` (Gold: `BEV-IoU ≥ 0,70`). |
| `[R-ABCDE-04]` | **Điểm/Che** | Vật có `≥ 5` điểm LiDAR hoặc xác nhận rõ trên camera trong `≤ 50,0 m` phải gán hộp; bật `occluded = 1` khi che khuất `≥ 15–20%`. Dưới `5` điểm không xác nhận camera → xóa (`E6`). |
| `[R-ABCDE-05]` | **Ranh giới** | Xe con/SUV/MPV → `Car`; bán tải/tải có thùng (`l ≥ 5,6 m` hoặc thùng hở) → `Truck`; xe buýt → `Bus`. Ngồi lái xe 2 bánh → `Cyclist`; đứng/đi bộ cạnh xe → `Pedestrian`. |
| `[R-ABCDE-06]` | **Trùng/Ma** | Giữ hộp trong `≤ 50,0 m`. Trùng cùng vật (`BEV-IoU > 0,30`) → xóa hộp trùng (`E6`). Cụm mặt đường/tường/cây không có thân vật trên camera → xóa hộp ma (`E6`). |

## 2. Bảng mã lỗi chốt (`E1–E8`)

| Mã | Tên lỗi | Ngưỡng nhận diện | Mức mặc định |
| :---: | --- | --- | :---: |
| `E1` | Sai hướng | Lệch `> 90°` (ngược đầu) = `nang`; lệch `30°–90°` = `chinh` | `nang` / `chinh` |
| `E2` | Sai đáy `z` | Đáy hở hoặc chìm `\|z - h/2 - ground_z\| > 0,30 m` so với mặt đường | `chinh` |
| `E3` | Sai cỡ | Dài/rộng/cao lệch `> ±15%` ngoài khoảng Bảng 4.3 VF | `chinh` |
| `E4` | Sai lớp | Nhầm lớp (`Pedestrian ↔ Cyclist` = `nang`; cặp khác = `chinh`) | `nang` / `chinh` |
| `E5` | Thiếu vật | Bỏ sót vật đủ điều kiện trong `≤ 50,0 m` (`≤ 30,0 m` = `nang`; `> 30–50 m` = `chinh`) | `nang` / `chinh` |
| `E6` | Hộp ma | `< 5` điểm không xác nhận camera, cụm đất/tường/cây, hoặc trùng `BEV-IoU > 0,30` | `chinh` |
| `E7` | Lệch tâm | Mắt thường lệch `> 0,30 m` so với cụm điểm; so Gold `BEV-IoU ∈ [0,50; 0,70)` | `chinh` |
| `E8` | `occluded` | Bật/tắt `occluded` sai so với ngưỡng che khuất `15–20%` | `nhe` |
