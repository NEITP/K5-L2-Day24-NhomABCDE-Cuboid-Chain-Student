# Báo cáo điểm yếu v0 · NhomABCDE

- **Nguồn:** `ket-qua/audit_log_r1.csv` (`58` dòng, `58/58 = 100,0%` dòng đủ mã lỗi, mức và bằng chứng; tổng hợp từ `scripts/audit_report.py` → `ket-qua/audit_report_r1.json`).
- **Phạm vi dữ liệu vòng 1 (đủ 5/5 phần việc):** `L1` (`13` dòng từ chuyển tiếp `r1_L1_T → K1 → K2`), `L2` (`17` dòng từ phản hồi kiểm chéo `script_report.md`), `L3` (`6` dòng từ `audit_L3_r1.csv`), `L4` (`17` dòng từ kiểm chéo `K1=Khoa`, `K2=Tien`), `L5` (`5` dòng từ chuyển tiếp `r1_L5_T → K1 → K2` khớp `review_delta_L5_vinh.csv`).
- **Phụ trách:** Trần Phạm Hoàng Phong (`Phong`)

## Bảng 1 · Mã lỗi × Tác giả (`nguon_loi = T`)

| Tác giả | Phần việc | Tổng hộp (`r1_T`) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng lỗi (`T`) | Lỗi (`T`) / 10 hộp | Ghi chú nguồn `PL` / `K1` đi kèm |
| --- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `Tien` | L1 | `57` | 0 | 6 | 2 | 0 | 0 | 0 | 0 | 0 | `8` | `1,404` | Thêm `5` lỗi `E8` nguồn `PL` (tổng `13` dòng; `6` đáy `E2` lệch `0,202–0,264 m` vượt mục tiêu Gold `0,20 m`) |
| `Vinh` | L2 | `60` | 1 | 10 | 1 | 0 | 1 | 3 | 0 | 0 | `16` | `2,667` | Thêm `1` lỗi `E6` nguồn `PL` (tổng `17` dòng) |
| `Quy` | L3 | `63` | 0 | 3 | 0 | 0 | 0 | 1 | 0 | 0 | `4` | `0,635` | Thêm `2` lỗi `E8` nguồn `PL` (tổng `6` dòng) |
| `Phong` | L4 | `81` | 0 | 0 | 6 | 0 | 0 | 7 | 1 | 0 | `14` | `1,728` | Thêm `2` lỗi `PL` (`E6`, `E8`) và `1` lỗi `K1` (`E3` `#4858`, tổng `17` dòng) |
| `Khoa` | L5 | `96` | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | `3` | `0,313` | Thêm `2` lỗi `E8` nguồn `PL` (tổng `5` dòng); `checks.py` báo `30` cờ sau lọc (`46` cờ bản trước lọc) |
| **Tổng** | **5 phần** | **357** | **1** | **22** | **9** | **0** | **1** | **11** | **1** | **0** | **45** | **1,261** | Cộng `12` lỗi `PL` + `1` lỗi `K1` = **`58` dòng** |

## Bảng 2 · Lỗi bị bỏ lọt × Người kiểm K1 (`luot = 3`, `nguon_loi ∈ {T, PL}`) & Lỗi gây thêm (`nguon_loi = K1`)

| Người kiểm (`K1` r1) | Phần việc kiểm | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt | Gây thêm (`K1`) |
| --- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Tien` | L5 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | `2` | `0` |
| `Vinh` | L1 | 0 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | `5` | `0` |
| `Quy` | L2 | 1 | 0 | 0 | 0 | 1 | 3 | 0 | 0 | `5` | `0` |
| `Phong` | L3 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | `2` | `0` |
| `Khoa` | L4 | 0 | 0 | 0 | 0 | 0 | 6 | 0 | 1 | `7` | `1` |

*(Ghi chú ca gây thêm `K1` tại `L4`: hộp `s04f05 #4858` được `K1` nới rộng `w=2,38 m`, `h=1,96 m` sát trần dung sai, được `K2` siết lại `w=2,08 m`, `h=1,72 m`.)*

## Bảng 3 · Mỗi người một điểm yếu, một hành động & mục tiêu Vòng 2

*(Chốt trước khi chạy Vòng 2. Chỉ số vòng 1 và mục tiêu vòng 2 dùng **cùng định nghĩa, đơn vị và cơ sở so sánh**, mục tiêu khác số vòng 1.)*

| Thành viên | Điểm yếu (có số liệu) | Hành động đo được ở vòng 2 | Chỉ số & đơn vị đo | Số vòng 1 | Mục tiêu vòng 2 |
| --- | --- | --- | --- | ---: | ---: |
| `Tien` | Còn `8` lỗi `E2+E3` trên `57` hộp `r1_L1_T` (`6` đáy vượt mục tiêu Gold `0,20 m` từ `0,202–0,264 m` và `2 E3` `#13196`, `#13232`; `3` ca đại diện ghi trong `cr_form.csv`) | Kiểm góc Side vòng điểm `4 m` đưa sai số đáy `≤ 0,20 m` (`ĐX-02`) và lọc/siết theo Đơn A `≤ 30,0 m`, `±5%/±10%` (`ĐX-04`) | `Lỗi (E2+E3) / 10 hộp` | `1,404` *(mốc CR: `0,526`)* | `0,200` |
| `Vinh` | Luật `R_CENTER_SHIFT` phát `48` cờ `E7` trên `58` hộp `≤ 50 m` tại `r1_L2_K2` (`script_report.md`) | Kiểm tra độ phủ cụm điểm `≥ 50%` hai chiều (phân vị `5%–95%`) và lọc nhiễu nền `z ≤ -4 m` trong `checks.py` trước vòng 2 | `Cờ R_CENTER_SHIFT / 10 hộp (58 hộp)` | `8,28` | `6,90` |
| `Quy` | Còn `3` lỗi sai đáy `E2 > 0,30 m` trên `63` hộp `r1_L3_T` (`#3003`, `#3011`, `#3023`, chiếm `50%` tổng lỗi L3) | Kiểm tra góc nhìn Side đối chiếu vòng điểm mặt đường `4 m` (mục tiêu `≤ 0,20 m` theo `ĐX-02`) và chạy `checks.py` trước khi chuyền tay | `Lỗi E2 / 10 hộp` | `0,476` | `0,100` |
| `Phong` | Còn `6` lỗi kích thước/khớp cụm điểm `E3` trên `81` hộp `r1_L4_T` (kèm `6` hộp ngoài `50 m` chưa lọc hết) | Chạy cổng QC `checks.py`, quét điểm LiDAR thò ngoài mép hộp trước khi lưu, xóa toàn bộ hộp `> 30,0 m` và siết `±5%/±10%` (Đơn A) | `Lỗi E3 / 10 hộp` | `0,741` | `0,250` |
| `Khoa` | Bản tác giả `r1_L5_T` (`96` hộp) còn `30` cờ trên bản `checks.py` sau lọc (`46` cờ trên bản trước lọc) kèm `3` đáy chìm `> 0,20 m` | Lọc phạm vi `≤ 30,0 m` theo Đơn A (`ĐX-04`) và chạy cổng QC `checks.py` xử lý hết cờ hình học trước khi chuyền `r2_L5_T` | `Cờ checks.py / 10 hộp` | `3,125` *(bản trước lọc: `4,792`)* | `2,500` |

## Bảng 4 · Lỗi lặp lại cả nhóm → Đề xuất đổi quy tắc (`cr_form.csv`)

| Mã lỗi | Số lần gặp (vòng 1) | Quy tắc v0 gây ra | Mã đề xuất (`de_xuat_id`) | Trạng thái (`cr_form.csv`) |
| :---: | ---: | --- | :---: | :---: |
| `E2` | `22` (`13` ca `> 0,30 m`, `9` ca `0,20–0,30 m`) | `R-ABCDE-01` chỉ kiểm đáy theo ngưỡng cứng `0,30 m`, chưa bắt buộc rà góc Side `4 m` và cổng QC trước khi lưu | `ĐX-02` | `da_duyet` |
| `E6` | `13` | `R-ABCDE-06` thiếu ngưỡng định lượng cho hộp ma mặt đường có `≥ 5` điểm (`≥ 85%` điểm `≤ ground_z + 0,22 m`, `p90 < 0,30 m`) | `ĐX-01` | `da_duyet` |
| `E3` | `10` | `R-ABCDE-03` dung sai `±15%` và phạm vi `50,0 m` rộng, áp dụng Đơn đổi yêu cầu A thu hẹp `≤ 30,0 m` và siết `±5%/±10%` | `ĐX-04` | `da_duyet` |
| `E4` | `3` ca tranh cãi (`#3023`, `#3029`, `#13185`) | `R-ABCDE-05` chưa quy định rõ ca dừng đèn đỏ kẹp yên chống chân (`Cyclist` vs `Pedestrian`) | `ĐX-03` | `cho_duyet` *(không áp dụng Vòng 2)* |

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp nhằm cải thiện quy trình, **không** dùng để xếp hạng cá nhân.
