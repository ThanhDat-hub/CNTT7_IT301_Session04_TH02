# PHÂN TÍCH VÀ THIẾT KẾ - TECHCOMBANK SAVINGS CLI

## 1. Phân tích bài toán

Chương trình mô phỏng nghiệp vụ tiết kiệm tích lũy của Techcombank. Tiền lãi được nhập vào gốc hằng tháng và tiếp tục được tính lãi ở tháng tiếp theo.

Công thức tính lãi:

```python
interest = balance * rate_bp // 120000
```

Trong đó:
- `balance`: số dư hiện tại (đồng).
- `rate_bp`: lãi suất năm tính bằng điểm cơ bản.
- `interest`: tiền lãi một tháng.

### Chức năng 1: Nhập tiền gửi và lãi suất

**Input:**
- Tiền gửi: số nguyên từ 1.000.000 đến 10.000.000.000 đồng.
- Lãi suất: từ 0 đến 20%/năm, tối đa 2 chữ số thập phân.

**Output:**
- Lưu tiền gửi và lãi suất nếu hợp lệ.
- In thông báo lỗi nếu dữ liệu không hợp lệ.

### Chức năng 2: Tính số dư sau n tháng

**Input:** Số tháng từ 1 đến 600.

**Output:** Số dư sau n tháng, đã bao gồm lãi nhập gốc.

Trường hợp nhập sai số tháng, chương trình thông báo lỗi và quay lại menu.

### Chức năng 3: Tính số tháng để đạt mục tiêu

**Input:** Số tiền mục tiêu.

**Output:** Số tháng ít nhất để số dư đạt hoặc vượt mục tiêu.

Các trường hợp đặc biệt:
- Nếu mục tiêu nhỏ hơn hoặc bằng tiền gửi ban đầu: kết quả là 0 tháng.
- Nếu tiền lãi mỗi tháng bằng 0 và chưa đạt mục tiêu: báo `Số dư không tăng, không bao giờ đạt mục tiêu`.
- Nếu cần hơn 600 tháng: báo `Cần hơn 600 tháng để đạt mục tiêu`.

### Chức năng 4: Bảng số dư cuối mỗi năm

**Input:** Số năm từ 1 đến 50.

**Output:** Danh sách số dư cuối mỗi năm, mỗi năm một dòng.

### Chức năng 5: Thoát

In lời chào tạm biệt và kết thúc chương trình.

## 2. Thiết kế các hàm đệ quy

### 2.1. Hàm balance_after(principal, rate_bp, months)

**Trường hợp cơ sở:**

Nếu `months <= 0`, trả về số dư hiện tại.

**Bước đệ quy:**

1. Tính lãi một tháng.
2. Cộng tiền lãi vào số dư.
3. Gọi lại hàm với số tháng giảm đi 1.

**Điều kiện dừng:**

Mỗi lần gọi, số tháng giảm một đơn vị. Khi số tháng bằng 0, hàm trả kết quả.

Số lần gọi tối đa khi tính 600 tháng là 601 lần, bao gồm lần gọi ban đầu và trường hợp cơ sở.

### 2.2. Hàm months_to_reach(principal, rate_bp, target, months=0)

**Trường hợp cơ sở:**

Nếu `principal >= target`, trả về số tháng hiện tại.

**Bước đệ quy:**

1. Tính tiền lãi một tháng.
2. Nếu tiền lãi bằng 0, phát sinh ValueError vì số dư không thể tăng.
3. Nếu đã đủ 600 tháng mà chưa đạt mục tiêu, phát sinh ValueError.
4. Cộng lãi vào số dư.
5. Gọi lại hàm với số tháng tăng thêm 1.

**Điều kiện dừng:**

- Đạt mục tiêu.
- Tiền lãi tháng bằng 0.
- Đã đạt giới hạn 600 tháng.

Nhờ kiểm tra tiền lãi bằng 0 trước khi gọi đệ quy, chương trình không bị gọi vô hạn khi lãi suất bằng 0 hoặc tiền lãi bị làm tròn xuống 0 đồng.

Số tầng gọi tối đa là 601 tầng: các lần gọi ứng với tháng 0 đến tháng 600. Giới hạn này nhỏ hơn nhiều so với giới hạn đệ quy mặc định thông thường của Python, do đó tránh được RecursionError trong điều kiện chạy bình thường.

### 2.3. Hàm yearly_table(principal, rate_bp, years)

**Trường hợp cơ sở:**

Nếu `years <= 0`, trả về danh sách rỗng.

**Bước đệ quy:**

1. Gọi `balance_after()` để tính số dư sau 12 tháng.
2. Đưa số dư cuối năm vào đầu danh sách kết quả.
3. Gọi lại `yearly_table()` với số dư mới và số năm giảm 1.

**Điều kiện dừng:**

Số năm giảm một đơn vị sau mỗi lần gọi. Khi số năm bằng 0, hàm trả về danh sách rỗng.

Với tối đa 50 năm, hàm chỉ cần tối đa 51 tầng gọi.

## 3. Luồng hoạt động của chương trình

1. Khởi tạo tiền gửi và lãi suất bằng `None`.
2. Hiển thị menu.
3. Nhận lựa chọn của người dùng.
4. Nếu chọn chức năng 1:
   - Đọc và kiểm tra tiền gửi.
   - Đọc và kiểm tra lãi suất.
   - Chỉ lưu dữ liệu khi cả hai hợp lệ.
5. Nếu chọn chức năng 2, 3 hoặc 4:
   - Kiểm tra đã nhập thông tin ở chức năng 1 chưa.
   - Nếu chưa, thông báo và quay lại menu.
   - Nếu đã nhập, thực hiện chức năng tương ứng.
6. Nếu dữ liệu không hợp lệ, bắt ValueError, in thông báo lỗi và quay lại menu.
7. Nếu chọn chức năng 5, in lời chào và kết thúc.

## 4. Kiểm tra các trường hợp đặc biệt

| Trường hợp | Kết quả mong đợi |
|---|---|
| Chưa nhập tiền gửi và chọn chức năng 2-4 | Thông báo yêu cầu nhập chức năng 1 |
| Mục tiêu nhỏ hơn tiền gửi | Trả về 0 tháng |
| Lãi suất bằng 0% và chưa đạt mục tiêu | Báo số dư không tăng |
| Tiền lãi tháng bị làm tròn thành 0 | Báo số dư không tăng |
| Cần hơn 600 tháng | Báo cần hơn 600 tháng |
| Nhập tiền gửi hoặc lãi suất sai | In lỗi và quay lại menu |
| Nhập số tháng hoặc số năm sai | In lỗi và quay lại menu |
| Nhập lựa chọn menu sai | In lỗi và quay lại menu |

## 5. Kết luận

Chương trình sử dụng đệ quy để giải quyết ba nghiệp vụ tính toán chính. Các hàm có trường hợp cơ sở rõ ràng và điều kiện dừng phù hợp, đặc biệt xử lý trường hợp tiền lãi bằng 0 và giới hạn 600 tháng để tránh đệ quy vô hạn hoặc vượt giới hạn đệ quy của Python.

Các hàm nghiệp vụ chỉ thực hiện tính toán, không gọi input() hoặc print(). Phần giao tiếp với người dùng được xử lý riêng trong main.py.