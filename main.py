
"""Chương trình menu dòng lệnh tiết kiệm tích lũy Techcombank."""
from tiet_kiem import (
    money,
    parse_money,
    parse_rate,
    balance_after,
    months_to_reach,
    yearly_table
)


def show_menu():
    """In menu chính."""
    print()
    print("===== TECHCOMBANK - TIẾT KIỆM TÍCH LŨY =====")
    print("1. Nhập tiền gửi và lãi suất")
    print("2. Số dư sau n tháng")
    print("3. Số tháng để đạt mục tiêu")
    print("4. Bảng số dư cuối mỗi năm")
    print("5. Thoát")


def read_count(prompt, low, high, message):
    """Đọc một số nguyên từ low đến high; sai báo ValueError(message)."""
    text = input(prompt).strip()

    if not text.isdecimal():
        raise ValueError(message)

    value = int(text)

    if not low <= value <= high:
        raise ValueError(message)

    return value


def main():
    """Vòng lặp menu. Chức năng 2-4 cần nhập thông tin ở chức năng 1 trước."""
    principal = None
    rate_bp = None

    while True:
        show_menu()

        try:
            choice = input("Chọn chức năng (1-5): ").strip()

            if choice == "1":
                # Nhập tiền gửi và lãi suất.
                new_principal = parse_money(
                    input("Tiền gửi (đồng): ")
                )

                new_rate_bp = parse_rate(
                    input("Lãi suất (%/năm): ")
                )

                # Chỉ lưu khi cả hai dữ liệu đều hợp lệ.
                principal = new_principal
                rate_bp = new_rate_bp

                print(
                    f"Đã lưu: gửi {money(principal)}, "
                    f"lãi {rate_bp / 100:.2f}%/năm."
                )

            elif choice in ("2", "3", "4"):
                # Kiểm tra đã nhập thông tin chức năng 1 chưa.
                if principal is None or rate_bp is None:
                    print(
                        "Chưa nhập tiền gửi và lãi suất "
                        "(chức năng 1)."
                    )
                    continue

                if choice == "2":
                    # Tính số dư sau n tháng.
                    months = read_count(
                        "Số tháng: ",
                        1,
                        600,
                        "Số tháng phải là số nguyên từ 1 đến 600"
                    )

                    result = balance_after(
                        principal,
                        rate_bp,
                        months
                    )

                    print(
                        f"Sau {months} tháng: {money(result)}"
                    )

                elif choice == "3":
                    # Tính số tháng để đạt mục tiêu.
                    target = parse_money(
                        input("Số tiền mục tiêu (đồng): ")
                    )

                    result = months_to_reach(
                        principal,
                        rate_bp,
                        target
                    )

                    print(
                        f"Cần {result} tháng để đạt {money(target)}."
                    )

                elif choice == "4":
                    # In bảng số dư cuối mỗi năm.
                    years = read_count(
                        "Số năm: ",
                        1,
                        50,
                        "Số năm phải là số nguyên từ 1 đến 50"
                    )

                    results = yearly_table(
                        principal,
                        rate_bp,
                        years
                    )

                    for index, balance in enumerate(results, start=1):
                        print(f"Năm {index}: {money(balance)}")

            elif choice == "5":
                print("Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!")
                break

            else:
                raise ValueError(
                    "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
                )

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
