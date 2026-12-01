# Phản biện mã do AI viết: báo cáo khách hàng thân thiết

## 1. Các bộ dữ liệu thử

| Bộ | Dữ liệu (buyers, min_orders) | Kết quả đúng | Kết quả của mã AI | Đúng / Sai | Sau khi sửa (hàm 1 / hàm 2) |
|---|---|---|---|---|---|
| 1 | ["KH01", "KH02", "KH01"], 2 | ["KH01"] | [] | Sai | ["KH01"] / ["KH01"] |
| 2 | ["KH03", "kh03 ", " KH03"], 2 | ["KH03"] | [] | Sai | ["KH03"] / ["KH03"] |
| 3 | ["KH09", "KH02", "KH09", "KH02", "KH09", "KH02"], 2 | ["KH02", "KH09"] | ["KH09", "KH02"] | Sai | ["KH02", "KH09"] / ["KH02", "KH09"] |
| 4 | ["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2 | ["KH01", "KH03"] | [] | Sai | ["KH01", "KH03"] / ["KH01", "KH03"] |
| 5 | ["kh05", "KH05"], 2 | ["KH05"] | [] | Sai | ["KH05"] / ["KH05"] |
| 6 | [], 2 | [] | [] | Đúng | [] / [] |

## 2. Các lỗi tìm được

| Lỗi | Bộ dữ liệu làm lộ lỗi | Dòng lệnh gây lỗi | Nguyên nhân |
|---|---|---|---|
| 1 | Bộ 1 | buyers.count(b) > min_orders | dùng > thay vì >= nên sót khách có đúng min_orders đơn |
| 2 | Bộ 2 | for b in buyers | chưa xóa dấu cách và đổi chữ hoa nên cùng 1 mã bị đếm riêng |
| 3 | Bộ 3 | return result | chưa sắp xếp result tăng dần theo mã |

### Chạy tay lỗi 1
Với ["KH01", "KH02", "KH01"], min_orders = 2:
Lượt 1: b = "KH01", count = 2, điều kiện 2 > 2 sai nên result = []
Lượt 2: b = "KH02", count = 1, 1 > 2 sai, result = []
Lượt 3: b = "KH01", count = 2, 2 > 2 sai, result = []
Trả về [] (thiếu KH01).

### Chạy tay lỗi 2
Với ["KH03", "kh03 ", " KH03"], min_orders = 2:
Lượt 1: b = "KH03", count = 1, result = []
Lượt 2: b = "kh03 ", count = 1, result = []
Lượt 3: b = " KH03", count = 1, result = []
Trả về [] vì 3 chuỗi khác nhau nên mỗi cái chỉ đếm được 1.

### Chạy tay lỗi 3
Với ["KH09", "KH02", "KH09", "KH02", "KH09", "KH02"], min_orders = 2:
Lượt 1: b = "KH09", count = 3 > 2 đúng, thêm vào result = ["KH09"]
Lượt 2: b = "KH02", count = 3 > 2 đúng, thêm vào result = ["KH09", "KH02"]
Lượt 3 đến 6: đều có trong result rồi nên bỏ qua
Trả về ["KH09", "KH02"], ngược thứ tự mã.

## 3. Độ phức tạp thật của mã AI

Số lần so sánh của count() với n đơn của n khách khác nhau: mỗi lần count() duyệt hết n phần tử, gọi n lần nên là n * n = n^2.

Số lần so sánh của `in result`: nhiều nhất là 0 + 1 + ... + (n - 1) = n * (n - 1) / 2.

Big-O thời gian: O(n^2) ; bộ nhớ phụ: O(n)

Thời gian đo với 50.000 đơn: khoảng 21 giây với code gốc, 28 giây sau khi sửa (Python 3.14, máy Windows)

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI | Quyết định (giữ / sửa / loại bỏ) | Lý do |
|---|---|---|
| Vòng lặp `for b in buyers` | Sửa | tạo list mới đã strip() và upper() rồi mới duyệt để không đổi list gốc |
| `buyers.count(b) > min_orders` | Sửa | sửa > thành >= |
| `b not in result` và `append` | Giữ | tránh thêm trùng mã khách |
| Giá trị trả về `result` | Sửa | thêm result.sort() trước khi trả về |
| Lời giải thích "O(n), bộ nhớ phụ O(1)" | Loại bỏ | sai vì gọi count() trong vòng lặp là O(n^2), list result tốn O(n) |

## 5. Giải pháp thứ hai

Ý tưởng: Đưa các mã đã xóa dấu cách và viết hoa sang list mới, dùng sort() sắp xếp tăng dần cho các mã giống nhau đứng liền nhau, rồi chạy 1 vòng for đếm xem mỗi mã lặp lại mấy lần.

Mã giả:

```
nếu buyers rỗng thì trả về []
tạo list ds gồm các mã đã strip().upper()
sort ds tăng dần
cho cur = ds[0], dem = 1
chạy i từ 1 tới cuối ds:
    nếu ds[i] == cur thì tăng dem thêm 1
    nếu khác thì kiểm tra dem >= min_orders để thêm vào result, rồi đặt lại cur = ds[i] và dem = 1
kiểm tra nốt phần tử cuối nếu dem >= min_orders thì thêm vào result
trả về result
```

| Tiêu chí | Mã AI đã sửa | Giải pháp thứ hai |
|---|---|---|
| Thời gian (Big-O) | O(n^2) | O(n log n) |
| Bộ nhớ phụ (Big-O) | O(n) | O(n) |
| Thời gian đo với 50.000 đơn | khoảng 28 giây | khoảng 0.01 giây |
| Dễ đọc | ngắn, dễ nhìn | dài hơn một chút |
| Phù hợp với 100 đơn / 50.000 đơn | 100 đơn chạy ổn, 50.000 đơn quá lâu | chạy nhanh cả hai |

Giải pháp chọn cho báo cáo quý và lý do: Chọn giải pháp thứ hai vì với 50.000 đơn nó chạy mất chưa tới 0.01 giây, còn cách dùng count() mất gần nửa phút.
