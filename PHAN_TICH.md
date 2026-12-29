# Phân tích và thiết kế: cước taxi Vinasun

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả khi hợp lệ | Trường hợp không hợp lệ |
|---|---|---|---|
| Chọn loại xe | Chuỗi `4` hoặc `7` | Chuỗi loại xe đã bỏ khoảng trắng | `Loại xe phải là 4 hoặc 7` |
| Đọc quãng đường | Chuỗi số km, từ `0.1` đến `999.9`, tối đa 1 số lẻ | Số nguyên theo đơn vị 0,1 km (ví dụ `12.5` → `125`) | `Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân` |
| Tra bậc | Số nguyên tenths | Chỉ số bậc từ 0 đến 3 | Không áp dụng với dữ liệu đã được kiểm tra |
| Tính một chuyến | Loại xe và quãng đường tenths | Tổng cước nguyên đồng | Loại xe sai được báo bằng ValueError |
| Tính nhiều chuyến | Chuỗi các quãng đường ngăn bởi `;` | Danh sách `(quãng đường, bậc, cước)` | Chuyến lỗi báo đúng số thứ tự; danh sách rỗng báo `Chưa nhập chuyến nào` |

Ví dụ hợp lệ: `12.5`, `10`, `0.1`, `999.9`, `12.5; 0.8; 31`. Các đầu vào `0`, `1000`, `12.55`, `1,5`, `5.`, `.5`, chữ hoặc chuỗi rỗng đều bị từ chối.

## 2. Luồng chương trình và menu phụ

- Khởi động với xe 4 chỗ.
- `1`: in bảng giá của loại xe hiện tại.
- `2`: nhận loại xe 4 hoặc 7; chỉ đổi xe khi dữ liệu hợp lệ.
- `3`: nhận một quãng đường, đổi sang tenths, tra bậc, tính và in cước.
- `4`: nhận nhiều quãng đường cách nhau bằng dấu `;`. Chỉ in kết quả sau khi toàn bộ danh sách hợp lệ; nếu có lỗi thì chỉ in thông báo lỗi.
- `5`: in lời chào tạm biệt và kết thúc.
- Lựa chọn khác: thông báo không hợp lệ và quay lại menu.

## 3. bisect_left hay bisect_right: bảng bậc

Ngưỡng được lưu theo đơn vị 0,1 km: `LIMITS = [10, 100, 300]`, tương ứng 1.0 km, 10.0 km và 30.0 km. Ngưỡng thuộc bậc thấp hơn nên dùng `bisect_left`.

| Quãng đường | tenths | bisect_left | Bậc hiển thị | bisect_right |
|---:|---:|---:|---:|---:|
| 1.0 km | 10 | 0 | 1 | 1 |
| 1.1 km | 11 | 1 | 2 | 1 |
| 10.0 km | 100 | 1 | 2 | 2 |
| 10.1 km | 101 | 2 | 3 | 2 |
| 30.0 km | 300 | 2 | 3 | 3 |
| 30.1 km | 301 | 3 | 4 | 3 |

`bisect_right` đẩy đúng điểm ngưỡng sang bậc kế tiếp, trái với quy tắc “đến 1 km”, “đến 10 km”, “đến 30 km”. Hàm `tier_of` dùng tìm kiếm nhị phân, không dùng if hay vòng lặp.

## 4. Cước lũy tiến: giải thuật, chạy tay 12.5 km

Cước lũy tiến nghĩa là mỗi phần quãng đường được tính theo đơn giá của bậc chứa phần đó, không lấy toàn bộ quãng đường nhân với đơn giá bậc cuối.

Với xe 4 chỗ và quãng đường 12.5 km:

| Phần quãng đường | Số km | Đơn giá | Thành tiền |
|---|---:|---:|---:|
| Bậc 1: 0–1 km | 1.0 | 12.000đ/km | 12.000đ |
| Bậc 2: trên 1–10 km | 9.0 | 15.800đ/km | 142.200đ |
| Bậc 3: trên 10–12.5 km | 2.5 | 13.600đ/km | 34.000đ |
| **Tổng** | **12.5** | | **188.200đ** |

Quãng đường được lưu bằng số nguyên phần mười km để tránh sai số số thực. Ví dụ `12.5 km` được lưu thành `125`; phép tính tiền dùng số nguyên nên kết quả ổn định và chính xác.

## 5. Thêm bậc mới; Big-O

Khi thêm bậc, cập nhật danh sách `LIMITS` và thêm đơn giá tương ứng vào hai danh sách trong `RATES`. Hàm in bảng và thuật toán tính cước dựa trên các danh sách này nên tự xử lý số bậc mới, không cần viết thêm nhánh if/elif riêng cho từng bậc.

Gọi `m` là số ngưỡng và `n` là số chuyến:

- `tier_of`: `O(log m)` do tìm kiếm nhị phân.
- `fare`: `O(m)` vì duyệt các bậc để cộng cước; với 4 bậc hiện tại, chi phí gần như hằng số.
- `many_trips`: `O(n × m)`; bộ nhớ kết quả `O(n)`. Với 100.000 chuyến và số bậc nhỏ, cách làm này đáp ứng yêu cầu kiểm tra thời gian.
