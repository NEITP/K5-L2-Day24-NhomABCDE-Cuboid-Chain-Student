# Guideline v1 · NhomABCDE (Day 24 · Áp dụng cho Vòng 2 & QC 5)

- **Kế thừa từ:** `guideline_v0.md`
- **Phụ trách:** Nguyễn Công Quý (`Quy`)
- **Nguyên tắc:** Chỉ áp dụng các đề xuất có `trang_thai = da_duyet` trong `ket-qua/cr_form.csv` và Đơn đổi yêu cầu chính thức từ Coach. Các đề xuất `cho_duyet` hoặc `tu_choi` **không** được áp dụng.

## 1. Changelog v0 → v1 (bắt buộc gắn mã đề xuất đã duyệt)

| Mã đề xuất (`de_xuat_id`) | Rule ID ảnh hưởng | Nội dung thay đổi | Người duyệt | Ghi chú áp dụng |
| :---: | :---: | --- | --- | --- |
| `ĐX-01` | `[TODO: R-ABCDE-XX]` | `[TODO: tóm tắt thay đổi từ cr_form.csv đã được duyệt]` | `[TODO]` | `da_duyet` |
| `ĐX-02` | `[TODO]` | `[TODO: cập nhật theo Đơn đổi yêu cầu A hoặc B của Coach lúc 16:25]` | Coach | `da_duyet` |

*(Liệt kê thêm nếu có nhiều đề xuất được duyệt; các đề xuất `cho_duyet` ghi riêng bên dưới để QA đánh dấu `ambiguous_pending=yes` khi lấy mẫu QC 5.)*

## 2. Bộ quy tắc hiện hành (v1)

| Rule ID | Chủ đề | Quy tắc chuẩn & Tiêu chí đo được (đã cập nhật v1) |
| --- | --- | --- |
| `[R-ABCDE-01]` | **Đáy chạm mặt đường** | `[TODO: giữ nguyên từ v0 hoặc cập nhật theo ĐX đã duyệt]` |
| `[R-ABCDE-02]` | **Hướng đầu xe (`yaw`)** | `[TODO]` |
| `[R-ABCDE-03]` | **Kích thước & Tâm** | `[TODO: lưu ý cập nhật nếu Coach áp Đơn A (±5% Car/Truck/Bus, ±10% Ped/Cyc, phạm vi 30 m)]` |
| `[R-ABCDE-04]` | **Che khuất & Thưa điểm** | `[TODO]` |
| `[R-ABCDE-05]` | **Ranh giới lớp** | `[TODO: lưu ý cập nhật nếu Coach áp Đơn B (tách Cyclist thành 2 hộp)]` |

## 3. Đề xuất đang chờ duyệt (`cho_duyet`) — KHÔNG áp dụng ở vòng 2

- `[TODO: ghi mã ĐX đang cho_duyet nếu có; tiếp tục dùng quy tắc v0 và gắn ambiguous_pending=yes nếu rơi vào mẫu QC 5]`
