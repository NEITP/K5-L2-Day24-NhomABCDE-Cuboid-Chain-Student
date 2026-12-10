# Guideline v0 · NhomABCDE (Day 24 · Dây chuyền cuboid)

- **Phạm vi:** Dữ liệu VF, 5 lớp cố định (`Car`, `Truck`, `Bus`, `Cyclist`, `Pedestrian`), kiểm trong bán kính ngang **≤ 50 m** theo tâm hộp, chế độ cuboid **Shape** thẳng đứng (`rx = ry = 0`).
- **Phụ trách:** Nguyễn Công Quý (`Quy`) · *Lưu ý: giữ bản v0 gọn trong tối đa 1 trang.*

## 1. Quy tắc đo được (Rule ID)

| Rule ID | Chủ đề | Quy tắc chuẩn & Tiêu chí đo được |
| --- | --- | --- |
| `[R-ABCDE-01]` | **Đáy chạm mặt đường** | Đáy hộp (`z - h/2`) phải sát hàng điểm mặt đường lân cận; khoảng hở hoặc chìm **≤ 0,30 m** (điều chỉnh bằng cách hạ/nâng cả hộp ở góc nhìn Side, không kéo riêng cạnh đáy). |
| `[R-ABCDE-02]` | **Hướng đầu xe (`yaw`)** | Mũi tên hướng đầu phải chỉ đúng phần đầu vật (đối chiếu đèn pha/đèn hậu/hướng di chuyển trên ảnh camera). Sai lệch cho phép **≤ 30°**; lệch `30°–90°` là E1 mức chính, lệch **> 90°** (ngược đầu) là E1 mức nặng. |
| `[R-ABCDE-03]` | **Kích thước & Tâm** | Kích thước `(l, w, h)` nằm trong khoảng Bảng 4.3 VF với dung sai **±15%** (Car: `3,8–5,3 × 1,7–2,1 × 1,4–2,1 m`; Truck: `2,0–16,0 × 1,5–2,6 × 0,8–4,1 m`; Bus: `10,0–18,5 × 2,5–3,1 × 3,0–3,5 m`; Cyclist: `1,6–3,5 × 0,5–1,5 × 1,4–2,0 m`; Pedestrian: `0,3–0,9 × 0,3–0,9 × 0,9–1,95 m`). Tâm hộp lệch cụm điểm **≤ 0,30 m** (khi chấm Gold: BEV-IoU ≥ 0,70). |
| `[R-ABCDE-04]` | **Che khuất & Thưa điểm** | Vật có **≥ 5 điểm LiDAR** trong hộp hoặc nhìn rõ toàn thân/phần lớn trên camera trong `≤ 50 m` phải được gán nhãn; bật `occluded = 1` khi bị che khuất **≥ 15–20%** diện tích quan sát (theo Day 13). Dưới 5 điểm và không xác nhận được trên camera → xóa hộp ma (`E6`). |
| `[R-ABCDE-05]` | **Ranh giới lớp (`Car/Truck`, `Ped/Cyc`)** | Xe bán tải / van chở hàng có thùng hở hoặc kết cấu tải phân vào `Truck`, xe con/SUV/MPV chở khách phân vào `Car`. Người ngồi lái xe 2 bánh là `Cyclist`; người đứng cạnh/dắt xe chân chạm đất là `Pedestrian`. Ca thiếu bằng chứng giữ nguyên và ghi chú chờ phân xử. |

## 2. Bảng mã lỗi chốt (`E1–E8`)

| Mã | Tên lỗi | Ngưỡng nhận diện | Mức mặc định |
| :---: | --- | --- | --- |
| `E1` | Sai hướng | Lệch `> 90°` (ngược đầu) = **nặng**; lệch `30°–90°` = **chính** | `nang` / `chinh` |
| `E2` | Sai đáy `z` | Đáy lơ lửng hoặc chìm `> 0,30 m` so với mặt đường | `chinh` |
| `E3` | Sai kích thước | Dài/rộng/cao lệch `> 15%` hoặc ngoài khoảng Bảng 4.3 | `chinh` |
| `E4` | Sai lớp | Nhầm lớp (`Pedestrian ↔ Cyclist` là **nặng**, các cặp khác là **chính**) | `nang` / `chinh` |
| `E5` | Thiếu vật | Thiếu hộp cho vật đủ điều kiện trong `≤ 50 m` (`≤ 30 m` = **nặng**, `> 30–50 m` = **chính**) | `nang` / `chinh` |
| `E6` | Hộp ma | Hộp không có vật thật (ít điểm, trùng mặt đất/tường/cây hoặc hộp trùng) | `chinh` |
| `E7` | Lệch tâm | Mắt thường: lệch `> 0,30 m` so với cụm điểm; so Gold: `BEV-IoU ∈ [0,50; 0,70)` | `chinh` |
| `E8` | Sai `occluded` | Bật/tắt `occluded` sai so với ngưỡng che khuất `15–20%` | `nhe` |
