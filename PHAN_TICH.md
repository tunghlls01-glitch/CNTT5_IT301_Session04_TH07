# Phân tích và thiết kế: đổi tiền Tết Vietcombank

## 1. Input / Output

Với chức năng 1 và 2, số tiền nhập ban đầu là chuỗi. Sau khi kiểm tra, chương trình chuyển thành số nguyên, trong khoảng 10.000đ đến 3.000.000đ và chia hết cho 10.000.

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Ít tờ nhất | Số tiền đổi. | In số tờ theo từng mệnh giá có dùng và ghi số tiền vào lịch sử. | Tiền sai in thông báo lỗi số tiền. |
| 2. Số cách đổi | Lựa chọn giải pháp và số tiền đổi. | In `Có <k> cách đổi <tiền>.` 10.000đ có 1 cách, 20.000đ có 2 cách, 30.000đ có 2 cách và 3.000.000đ có 393119 cách. | Sai số tiền thì báo lỗi. Sai menu phụ in `Lựa chọn không hợp lệ.` |
| 3. Lịch sử | Chọn `3`. | In từng dòng `Đã đổi: <tiền>` theo thứ tự đổi. | Nếu lịch sử rỗng, in `Chưa có lượt đổi nào.` |
| 4. Đo | Chọn `4`. | In bảng mili giây cho 500.000đ, 1.000.000đ và 1.500.000đ. | Xóa cache trước mỗi lượt đo giải pháp 2. |
| 5. Thoát | Chọn `5`. | In `Chúc mừng năm mới! Hẹn gặp lại.` rồi thoát. | — |

Tiền sai in `Lỗi: Số tiền phải là bội của 10.000đ, từ 10.000đ đến 3.000.000đ`. Sai menu chính in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`

## 2. Luồng chương trình

1. Tạo lịch sử rỗng, hiện menu và đọc lựa chọn.
2. Chọn 1 thì đọc tiền. Lấy nhiều nhất có thể ở mệnh giá hiện tại, rồi gọi đệ quy với tiền còn dư và mệnh giá kế tiếp. Khi tiền còn lại bằng 0 thì dừng. In phương án và lưu lượt đổi.
3. Chọn 2 thì đọc giải pháp, kiểm tra tiền, gọi hàm tương ứng và in kết quả. Thứ tự đưa tờ không làm tăng số cách.
4. Chọn 3 thì in lịch sử. Chọn 4 thì in bảng đo. Chọn 5 thì thoát.
5. Khi nhập sai, in thông báo và hiện lại menu.

## 3. Hai giải pháp đếm số cách đổi

### Giải pháp 1 (cây lời gọi với 50.000đ)

Ở mỗi mệnh giá, chia thành hai nhánh. Nhánh dùng thêm một tờ giảm số tiền và giữ nguyên mệnh giá. Nhánh bỏ qua giữ số tiền và chuyển đến mệnh giá kế tiếp.

Trong cây, `T(tiền, mệnh giá)` dùng đơn vị nghìn đồng. Các mệnh giá 500, 200 và 100 đều lớn hơn 50. Nhánh dùng thêm ở các mức này trả 0, nên theo nhánh bỏ qua sẽ đến `T(50, 50)`.

```text
T(50, 50)
├── T(0, 50) → 1
└── T(50, 20)
    ├── T(30, 20)
    │   ├── T(10, 20)
    │   │   ├── T(-10, 20) → 0
    │   │   └── T(10, 10) → 1
    │   └── T(30, 10) → 1
    └── T(50, 10) → 1
```

Ở mệnh giá 10, nhánh dùng thêm tiếp tục trừ 10 cho đến khi về 0. Ví dụ, nhánh `T(50, 10)` gọi lại `T(30, 10)`, và cả hai nhánh đó đều đi qua `T(10, 10)`. Những lời gọi giống nhau bị tính lại, nên giải pháp 1 chậm dần khi số tiền tăng. Tổng là 4 cách.

```text
Nếu tiền còn lại bằng 0, trả 1
Nếu tiền âm hoặc hết mệnh giá, trả 0
Đếm nhánh dùng thêm một tờ của mệnh giá hiện tại
Đếm nhánh bỏ qua mệnh giá hiện tại
Trả tổng của hai nhánh
```

### Giải pháp 2

Dùng `lru_cache` để lưu kết quả theo số tiền còn lại và vị trí mệnh giá. Khi chỉ còn mệnh giá cuối, chia hết thì có đúng một cách. Bước này bỏ được chuỗi lời gọi trừ từng tờ 10.000đ.

Với 50.000đ, sau khi bỏ qua ba mệnh giá lớn, cây còn lại như sau. Giải pháp 2 xét nhánh bỏ qua trước.

```text
D(50, 50)
├── D(50, 20)
│   ├── D(50, 10) → 1
│   └── D(30, 20)
│       ├── D(30, 10) → 1
│       └── D(10, 20)
│           ├── D(10, 10) → 1
│           └── D(-10, 20) → 0
└── D(0, 50) → 1
```

```text
Nếu đã có kết quả của (tiền, vị trí mệnh giá), dùng lại
Nếu tiền bằng 0, trả 1
Nếu tiền âm hoặc hết mệnh giá, trả 0
Nếu chỉ còn mệnh giá cuối, trả 1 khi chia hết, còn lại trả 0
Đếm nhánh bỏ qua và nhánh dùng thêm một tờ
Lưu và trả tổng của hai nhánh
```

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (số đo) | Tính lại nhiều bài toán con. | Mỗi cặp tiền và vị trí chỉ cần tính một lần khi kết quả còn trong cache. |
| Bộ nhớ phụ | Các lời gọi đang chờ trên ngăn xếp. | Ngăn xếp và cache chứa kết quả đã tính. |
| Độ sâu đệ quy | Có thể đi xuống từng tờ, kể cả tờ 10.000đ. | Tới mệnh giá cuối thì kiểm tra chia hết và trả kết quả ngay. |
| Độ dễ đọc | Hai nhánh ngắn, dễ vẽ cây. | Có thêm cache và điều kiện xử lý mệnh giá cuối. |
| Phù hợp quầy đổi tiền | Dùng thử với số tiền nhỏ. | Phù hợp với số tiền lớn và các lượt truy vấn lặp. |

**Phiên bản Python, máy đo** Điền sau khi tự chạy chức năng 4.

| Số tiền | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 500.000đ | | |
| 1.000.000đ | | |
| 1.500.000đ | | |

**Lựa chọn và lý do**

Chọn giải pháp 2 cho quầy đổi tiền vì dùng lại được bài toán con và xử lý trực tiếp khi chỉ còn mệnh giá cuối. Hai giải pháp cho cùng số cách đổi.
