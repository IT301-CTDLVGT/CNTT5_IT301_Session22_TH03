# Phân tích và thiết kế: khung giờ đông chuyến của Be

## 1. Input / Output

Dữ liệu hệ thống khởi tạo từ `make_trips()`: danh sách `trips` gồm `n = 24` số nguyên ứng với số chuyến từ giờ `0` đến giờ `23`. Dữ liệu gốc `trips` không bị thay đổi sau bất kỳ chức năng nào (Bẫy 4).

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo / hành vi trong các bẫy |
|---|---|---|---|
| **1. Xem số chuyến từng giờ** | Chọn `"1"` (`str`) | Từng dòng `<giờ>h: <số> chuyến` (từ `0h` đến `23h`), dòng cuối `Có 24 giờ` | **Bẫy 4**: chỉ đọc `trips`, không sửa đổi list gốc. |
| **2. Khung giờ đông nhất** | Chọn `"2"`, số giờ khung `k` (`str` -> `int`, `1 <= k <= 24`) | `Đông nhất: <s>h-<s+k-1>h, <tổng> chuyến` (VD `k = 3`: `Đông nhất: 17h-19h, 1410 chuyến`) | **Bẫy 1** (bằng nhau): `k = 1`, giờ 8 và giờ 18 cùng 510 chuyến -> in khung sớm nhất `Đông nhất: 8h-8h, 510 chuyến`.<br>**Bẫy 2** (biên): `k = 1` xét 24 khung; `k = 24` xét 1 khung `0h-23h`.<br>**Bẫy 3** (`k` sai: `0`, `25`, `-3`, `abc`, rỗng): in `Lỗi: Số giờ phải là số nguyên từ 1 đến 24` (hàm `busiest` nhận `k` sai trả `None`, không lỗi chỉ số).<br>**Bẫy 5** (`n = 300.000, k = 100.000`): hoàn thành trong `< 2` giây nhờ cửa sổ trượt. |
| **3. Khung giờ vắng nhất** | Chọn `"3"`, số giờ khung `k` (`str` -> `int`, `1 <= k <= 24`) | `Vắng nhất: <s>h-<s+k-1>h, <tổng> chuyến` (VD `k = 3`: `Vắng nhất: 2h-4h, 45 chuyến`) | **Bẫy 1**: nhiều khung cùng tổng nhỏ nhất -> chọn khung sớm nhất.<br>**Bẫy 2**: `k = 24` -> `Vắng nhất: 0h-23h, 5550 chuyến`.<br>**Bẫy 3**: `k` sai -> in `Lỗi: Số giờ phải là số nguyên từ 1 đến 24` (hàm `quietest` trả `None`). |
| **4. Trung bình trượt** | Chọn `"4"`, số giờ khung `k` (`str` -> `int`, `1 <= k <= 24`) | `Trung bình trượt <k> giờ (<m> khung): <gt_1> <gt_2> ...` (làm tròn 1 chữ số thập phân, cách nhau 1 dấu cách) | **Bẫy 2**: `k = 1` có 24 khung; `k = 24` có 1 khung (`Trung bình trượt 24 giờ (1 khung): 231.2`).<br>**Bẫy 3**: `k` sai -> in `Lỗi: Số giờ phải là số nguyên từ 1 đến 24` (hàm `moving_average` trả `[]`). |
| **5. Thoát** | Chọn `"5"` (`str`) | `Tạm biệt!` và kết thúc vòng lặp | Dừng chương trình an toàn. |
| **Chọn menu sai** | Chuỗi khác `"1"`..`"5"` (VD `"7"`, `""`) | *(Không hợp lệ)* | In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và quay lại menu chính, không dừng chương trình. |

## 2. Luồng chương trình

### Các bước thực thi (mã giả)

```text
B1: Khởi tạo trips <- make_trips(), total_hours <- len(trips)
B2: Lặp vô hạn:
    2.1. Gọi show_menu() để in menu chức năng (1-5)
    2.2. Đọc lựa chọn choice <- input("Chọn chức năng (1-5): ").strip()
    2.3. Nếu choice == "1":
            Duyệt từng (hour, count) trong trips:
                In "<hour>h: <count> chuyến"
            In "Có <total_hours> giờ"
    2.4. Ngược lại nếu choice == "2":
            Đọc chuỗi k từ bàn phím, kiểm tra bằng check_window(raw, total_hours)
            Nếu ValueError -> in "Lỗi: <thông báo>" và quay lại đầu vòng lặp
            Gọi (start, total) <- busiest(trips, k)
            In "Đông nhất: <span(start, k)>, <total> chuyến"
    2.5. Ngược lại nếu choice == "3":
            Đọc và kiểm tra k bằng check_window(raw, total_hours)
            Nếu ValueError -> in "Lỗi: <thông báo>" và quay lại đầu vòng lặp
            Gọi (start, total) <- quietest(trips, k)
            In "Vắng nhất: <span(start, k)>, <total> chuyến"
    2.6. Ngược lại nếu choice == "4":
            Đọc và kiểm tra k bằng check_window(raw, total_hours)
            Nếu ValueError -> in "Lỗi: <thông báo>" và quay lại đầu vòng lặp
            Gọi averages <- moving_average(trips, k)
            Định dạng từng phần tử với 1 chữ số thập phân, nối bằng dấu cách
            In "Trung bình trượt <k> giờ (<len(averages)> khung): <chuỗi giá trị>"
    2.7. Ngược lại nếu choice == "5":
            In "Tạm biệt!"
            Thoát vòng lặp (kết thúc chương trình)
    2.8. Ngược lại:
            In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Các bước, lưu đồ của `window_sums`; chạy tay `k = 3`

### Các bước của thuật toán `window_sums(trips, k)`

- **B1**: Lấy độ dài danh sách `total_hours = len(trips)`.
- **B2**: Kiểm tra điều kiện hợp lệ: nếu `k <= 0` hoặc `k > total_hours` thì trả về danh sách rỗng `[]` và kết thúc.
- **B3**: Tính tổng khung đầu tiên (gồm `k` giờ từ `0` đến `k - 1`): `current_sum = sum(trips[:k])`.
- **B4**: Khởi tạo danh sách kết quả `sums = [current_sum]` và biến chạy `end_hour = k`.
- **B5**: Lặp khi `end_hour < total_hours`:
  - **B5.1**: Cập nhật tổng cửa sổ trượt bằng cách thêm giờ mới đi vào (`trips[end_hour]`) và bỏ giờ cũ vừa rời khỏi khung (`trips[end_hour - k]`):
    `current_sum = current_sum + trips[end_hour] - trips[end_hour - k]`
  - **B5.2**: Thêm `current_sum` vào cuối `sums`.
  - **B5.3**: Tăng `end_hour` lên 1.
- **B6**: Trả về `sums` và kết thúc.

### Lưu đồ của `window_sums(trips, k)`

```mermaid
flowchart TD
    Start(["Bắt đầu: trips, k"]) --> B1["total_hours = len(trips)"]
    B1 --> B2{"k <= 0 hoặc k > total_hours?"}
    B2 -- "Đúng" --> RetEmpty(["Trả về []"])
    B2 -- "Sai" --> B3["current_sum = sum(trips[:k])<br/>sums = [current_sum]<br/>end_hour = k"]
    B3 --> B5{"end_hour < total_hours?"}
    B5 -- "Đúng" --> B51["current_sum = current_sum + trips[end_hour] - trips[end_hour - k]<br/>sums.append(current_sum)<br/>end_hour = end_hour + 1"]
    B51 --> B5
    B5 -- "Sai" --> RetSums(["Trả về sums"])
```

### Bảng chạy tay với `k = 3` cho 5 khung đầu tiên

Dữ liệu đầu ngày của `make_trips()`:
`0h: 40`, `1h: 25`, `2h: 15`, `3h: 10`, `4h: 20`, `5h: 60`, `6h: 180`, ...

| Khung | Giờ thêm vào | Giờ bỏ ra | Tổng |
|---|---|---|---|
| `0h-2h` | Khởi tạo: `0h (40)`, `1h (25)`, `2h (15)` | Không có | `40 + 25 + 15 = 80` |
| `1h-3h` | `3h (10)` | `0h (40)` | `80 + 10 - 40 = 50` |
| `2h-4h` | `4h (20)` | `1h (25)` | `50 + 20 - 25 = 45` |
| `3h-5h` | `5h (60)` | `2h (15)` | `45 + 60 - 15 = 90` |
| `4h-6h` | `6h (180)` | `3h (10)` | `90 + 180 - 10 = 260` |

## 4. Số khung; dấu so sánh trong `busiest`

### Số khung khi có `n` giờ và khung `k` giờ

- Một khung dài `k` giờ bắt đầu tại giờ `s` sẽ kết thúc tại giờ `s + k - 1`.
- Để khung nằm hoàn toàn trong phạm vi `0 .. n - 1`, ta cần `s >= 0` và `s + k - 1 <= n - 1`, suy ra `0 <= s <= n - k`.
- Số giá trị nguyên của `s` trong đoạn `[0, n - k]` là:
  $$m = (n - k) - 0 + 1 = n - k + 1 \text{ khung}$$
- Kiểm tra các trường hợp biên với `n = 24`:
  - `k = 1`: `24 - 1 + 1 = 24` khung (`0h-0h` đến `23h-23h`).
  - `k = 24`: `24 - 24 + 1 = 1` khung (`0h-23h`).

### Vì sao `k > n` thì không có khung nào?

- Mỗi khung đòi hỏi đủ `k` giờ liên tiếp trong dữ liệu. Khi `k > n`, tổng số giờ hiện có trong dữ liệu ít hơn độ dài yêu cầu của khung, nên ngay cả khung đầu tiên bắt đầu ở giờ `0` cũng cần đến giờ `k - 1 > n - 1` (vượt ngoài danh sách).
- Theo công thức, khi `k > n` thì `n - k + 1 <= 0`, tức không tồn tại bất kỳ chỉ số bắt đầu `s` hợp lệ nào. Do đó `window_sums` phải trả về `[]`, còn `busiest` và `quietest` trả về `None`.

### Trong `busiest`, dùng `>` hay `>=` để giữ khung sớm nhất?

- Phải dùng dấu **`>`** (so sánh lớn hơn nghiêm ngặt): `if sums[start_hour] > best_total:`.
- **Giải thích bằng ví dụ `k = 1` với giờ 8 và giờ 18**:
  - Trong `make_trips()`, giờ `8` có `510` chuyến và giờ `18` cũng có `510` chuyến (đây là giá trị lớn nhất trong ngày).
  - Vì ta duyệt `sums` theo thứ tự thời gian từ trái sang phải (`start_hour` tăng từ `0` đến `23`):
    - Tại `start_hour = 8`: `sums[8] = 510 > best_total` (khi đó là `420` ở giờ `7`) -> cập nhật `best_start = 8`, `best_total = 510`.
    - Tại `start_hour = 18`: `sums[18] = 510`:
      - Nếu dùng **`>`**: điều kiện `510 > 510` là **Sai**, chương trình **không cập nhật**, giữ lại khung sớm hơn là `8h-8h`.
      - Nếu dùng **`>=`** (lỗi của bản cũ): điều kiện `510 >= 510` là **Đúng**, chương trình ghi đè `best_start = 18`, trả về khung muộn hơn là `18h-18h`.
- *(Tương tự, trong `quietest` dùng dấu `<` nghiêm ngặt để khi nhiều khung có tổng nhỏ nhất bằng nhau vẫn giữ khung sớm nhất.)*

## 5. Số phép cộng và Big-O

Xét trường hợp dữ liệu lớn: `n = 300.000` giờ, kích thước khung `k = 100.000` giờ.
Số khung cần tính là: `m = n - k + 1 = 300.000 - 100.000 + 1 = 200.001` khung.

### Bản cũ (cộng lại từng khung từ đầu)

- Để tính tổng 1 khung gồm `k` phần tử, cần `k - 1` phép cộng (hoặc `k` phép cộng nếu khởi tạo biến tổng từ `0`).
- Tổng số phép cộng cho cả `m = 200.001` khung:
  - Tính theo `k - 1` phép cộng/khung: `200.001 × 99.999 = 19.999.899.999` (xấp xỉ **20 tỷ** phép cộng).
  - Tính theo `k` phép cộng/khung: `200.001 × 100.000 = 20.000.100.000` (xấp xỉ **20 tỷ** phép cộng).
- **Độ phức tạp thời gian**: $O((n - k + 1) \cdot k) = O(n \cdot k)$ (trong trường hợp xấu nhất $k \approx n / 2$ đạt $O(n^2)$).

### Bản mới (cửa sổ trượt)

- Khung đầu tiên (`0` đến `k - 1`): cần `k - 1 = 99.999` phép cộng (hoặc `k = 100.000` nếu cộng từ `0`).
- `n - k = 200.000` bước trượt tiếp theo: mỗi bước chỉ thực hiện **1 phép cộng** (thêm giờ mới) và **1 phép trừ** (bỏ giờ cũ).
- Tổng số phép toán:
  - Số phép cộng: `(k - 1) + (n - k) = n - 1 = 299.999` phép cộng (kèm `200.000` phép trừ).
  - Tổng số phép cộng và trừ: `(k - 1) + 2(n - k) = 99.999 + 400.000 = 499.999` phép toán (chưa tới **500 nghìn** phép toán).
- **Độ phức tạp thời gian**: $O(n)$ (tuyến tính theo số giờ `n`, chỉ duyệt qua mỗi phần tử tối đa 2 lần).

### Bảng so sánh tổng hợp

| Tiêu chí | Bản cũ (cộng lại từng khung) | Bản mới (cửa sổ trượt) |
|---|---|---|
| Số phép cộng (`n = 300.000, k = 100.000`) | `19.999.899.999` (~20 tỷ) | `299.999` phép cộng (+ `200.000` phép trừ, tổng ~500 nghìn) |
| Tốc độ tương đối | Rất chậm (hàng giờ) | Nhanh hơn ~40.000 lần (chạy xong trong chưa đến 1 giây) |
| Độ phức tạp thời gian (Big-O) | $O(n \cdot k)$ (xấu nhất $O(n^2)$) | $O(n)$ |
| Độ phức tạp không gian (lưu `sums`) | $O(n - k + 1)$ | $O(n - k + 1)$ |
