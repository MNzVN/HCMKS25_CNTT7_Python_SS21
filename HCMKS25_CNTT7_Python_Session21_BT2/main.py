import logging

from pos_logic import (
    DRINK_MENU,
    add_to_order,
    calculate_total,
    ItemNotFoundError,
    InvalidQuantityError
)

def show_menu():
    print("\n========== HIGHLANDS MINI POS ==========")
    print("1. Xem thực đơn")
    print("2. Thêm món vào giỏ")
    print("3. Xem giỏ hàng & Tính tổng tiền")
    print("4. Thanh toán & Xóa giỏ hàng")
    print("5. Thoát ca làm việc")
    print("========================================")


def view_drinks():
    print("\n--- THỰC ĐƠN HIGHLANDS COFFEE ---")

    for code, drink in DRINK_MENU.items():
        print(
            f"[{code}] - {drink['name']} - "
            f"{drink['price']:,} VNĐ"
        )


def view_order(order):
    if not order:
        print(
            "Giỏ hàng trống, vui lòng chọn món "
            "(Chức năng 2)."
        )
        return

    print("\n--- GIỎ HÀNG HIỆN TẠI ---")

    total = 0

    for item in order:
        drink = DRINK_MENU[item["code"]]
        amount = drink["price"] * item["quantity"]
        total += amount

        print(
            f"{item['code']} - "
            f"{drink['name']} - "
            f"{item['quantity']} - "
            f"{amount:,} VNĐ"
        )

    print(f"\nTổng tiền: {total:,} VNĐ")


def checkout(order):
    if not order:
        print(
            "Giỏ hàng trống, vui lòng chọn món "
            "(Chức năng 2)."
        )
        return

    total = calculate_total(order)

    print(f"Tổng tiền cần thanh toán: {total:,} VNĐ")

    choice = input(
        f"Xác nhận thanh toán "
        f"{total:,} VNĐ? (y/n): "
    ).lower()

    if choice == "y":
        logging.info("Checkout successful")
        order.clear()
        print("Thanh toán thành công.")
        print("Giỏ hàng đã được làm trống.")

    elif choice == "n":
        print("Đã hủy thao tác thanh toán.")

    else:
        print("Lựa chọn không hợp lệ. Thanh toán đã bị hủy.")


def main():
    order = []

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ")

        if choice == "1":
            view_drinks()

        elif choice == "2":
            print("\n--- THÊM MÓN VÀO GIỎ ---")

            try:
                code = input("Nhập mã đồ uống: ")

                quantity = int(
                    input("Nhập số lượng: ")
                )

                add_to_order(
                    order,
                    code,
                    quantity
                )

                code = code.strip().upper()

                print(
                    f"Đã thêm {quantity} x "
                    f"{DRINK_MENU[code]['name']} "
                    f"vào giỏ hàng."
                )

            except ValueError:
                logging.error(
                    "ValueError - "
                    "Invalid quantity input"
                )
                print(
                    "Vui lòng nhập số lượng "
                    "là một số nguyên!"
                )

            except ItemNotFoundError:
                logging.warning(
                    f"ItemNotFoundError - "
                    f"Code: {code}"
                )
                print(
                    "Mã đồ uống không hợp lệ, "
                    "vui lòng kiểm tra lại thực đơn!"
                )

            except InvalidQuantityError:
                logging.warning(
                    f"InvalidQuantityError - "
                    f"Quantity: {quantity}"
                )
                print("Số lượng phải lớn hơn 0!")

        elif choice == "3":
            view_order(order)

        elif choice == "4":
            checkout(order)

        elif choice == "5":
            logging.info(
                "Cashier logged out. "
                "System shutdown."
            )
            print(
                "Đã thoát ca làm việc. "
                "Hẹn gặp lại!"
            )
            break

        else:
            print("Lựa chọn không hợp lệ.")

if __name__ == "__main__":
    main()