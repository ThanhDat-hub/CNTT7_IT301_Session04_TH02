
"""
Nghiệp vụ tính tiết kiệm tích lũy (lãi nhập gốc hằng tháng) của Techcombank.

Tiền tính bằng đồng (số nguyên). Lãi suất lưu bằng điểm cơ bản một năm:
6,5%/năm là 650.

Lãi một tháng = số dư * lãi suất // 120000.

Các hàm tính toán sử dụng đệ quy, không dùng vòng lặp.
"""

MAX_MONTHS = 600


def money(amount):
    """Có sẵn. 100500000 -> '100.500.000đ'."""
    return f"{amount:,}".replace(",", ".") + "đ"


def parse_money(text):
    """Số tiền gửi: số nguyên từ 1.000.000 đến 10.000.000.000; sai báo ValueError."""
    text = text.strip()

    if not text.isdigit() or not 1000000 <= int(text) <= 10000000000:
        raise ValueError(
            "Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000"
        )

    return int(text)


def parse_rate(text):
    """'6,5' hoặc '6.5' -> 650 điểm cơ bản; từ 0 đến 20, tối đa 2 chữ số thập phân."""
    message = "Lãi suất phải từ 0 đến 20 (%/năm), tối đa 2 chữ số thập phân"

    text = text.strip().replace(",", ".")
    whole, _, frac = text.partition(".")

    if not whole.isdigit() or len(frac) > 2 or (frac and not frac.isdigit()):
        raise ValueError(message)

    value = int(whole) * 100 + int((frac + "00")[:2])

    if value > 2000:
        raise ValueError(message)

    return value


def balance_after(principal, rate_bp, months):
    """
    Tính số dư sau months tháng.
    Lãi được nhập vào gốc mỗi tháng.
    Sử dụng đệ quy, không dùng vòng lặp.
    """

    # Trường hợp cơ sở: đã hết số tháng cần tính.
    if months <= 0:
        return principal

    # Tính lãi một tháng.
    interest = principal * rate_bp // 120000

    # Cộng lãi vào gốc.
    new_balance = principal + interest

    # Đệ quy tính các tháng còn lại.
    return balance_after(new_balance, rate_bp, months - 1)


def months_to_reach(principal, rate_bp, target, months=0):
    """
    Tính số tháng ít nhất để số dư >= target.

    Nếu đã đạt mục tiêu: trả về số tháng hiện tại.
    Nếu lãi tháng bằng 0: báo ValueError.
    Nếu cần hơn MAX_MONTHS tháng: báo ValueError.
    """

    # Trường hợp cơ sở: đã đạt mục tiêu.
    if principal >= target:
        return months

    # Tính lãi tháng tiếp theo.
    interest = principal * rate_bp // 120000

    # Bẫy 1: lãi bằng 0 thì số dư không thể tăng.
    if interest == 0:
        raise ValueError(
            "Số dư không tăng, không bao giờ đạt mục tiêu"
        )

    # Bẫy 2: đã đủ 600 tháng nhưng chưa đạt mục tiêu.
    if months >= MAX_MONTHS:
        raise ValueError(
            "Cần hơn 600 tháng để đạt mục tiêu"
        )

    # Cập nhật số dư và gọi đệ quy cho tháng tiếp theo.
    new_balance = principal + interest

    return months_to_reach(
        new_balance,
        rate_bp,
        target,
        months + 1
    )


def yearly_table(principal, rate_bp, years):
    """
    Trả về danh sách số dư cuối mỗi năm.
    Năm đầu tiên đứng trước.
    Sử dụng đệ quy, không dùng vòng lặp.
    """

    # Trường hợp cơ sở: không còn năm nào cần tính.
    if years <= 0:
        return []

    # Tính số dư sau 12 tháng.
    year_end_balance = balance_after(
        principal,
        rate_bp,
        12
    )

    # Đệ quy tính các năm tiếp theo.
    return [year_end_balance] + yearly_table(
        year_end_balance,
        rate_bp,
        years - 1
    )
