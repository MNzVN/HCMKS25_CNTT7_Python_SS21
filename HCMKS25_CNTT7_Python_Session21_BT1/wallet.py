import logging
import re

logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class InvalidAmountError(Exception):
    pass

class InsufficientBalanceError(Exception):
    pass

class Wallet:
    """MoMo Wallet."""

    def __init__(self):
        self.balance = 0

    def deposit(self, amount):
        """Deposit money."""
        if amount <= 0:
            raise InvalidAmountError

        self.balance += amount

        logging.info(
            f"Deposit successful: +{amount} VND. "
            f"Current Balance: {self.balance}"
        )

    def transfer(self, phone, amount):
        """Transfer money."""
        if amount <= 0:
            raise InvalidAmountError

        if amount > self.balance:
            raise InsufficientBalanceError

        if amount >= 10000000:
            logging.warning(
                f"High value transaction detected: "
                f"{amount} VND to {phone}"
            )

        self.balance -= amount

        logging.info(
            f"Transfer successful: -{amount} VND to "
            f"{phone}. Current Balance: {self.balance}"
        )

    def show_balance(self):
        """Show balance."""
        logging.info(
            f"Balance checked. Current Balance: {self.balance}"
        )
        return self.balance


def display_menu():
    print("\n========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví")
    print("2. Chuyển tiền")
    print("3. Xem số dư hiện tại")
    print("4. Thoát chương trình")
    print("=====================================")


def main():
    wallet = Wallet()

    while True:
        display_menu()
        choice = input("Chọn chức năng (1-4): ")

        if choice == "1":
            print("\n--- NẠP TIỀN VÀO VÍ ---")

            try:
                amount = int(input("Nhập số tiền cần nạp: "))
                wallet.deposit(amount)

                print(
                    f"\nNạp tiền thành công: "
                    f"+{amount:,} VND"
                )
                print(
                    f"Số dư hiện tại: "
                    f"{wallet.balance:,} VND"
                )

            except ValueError:
                logging.error(
                    "ValueError: Invalid numeric input "
                    "for deposit."
                )
                print("Lỗi: Vui lòng nhập số tiền hợp lệ.")

            except InvalidAmountError:
                logging.error(
                    f"InvalidAmountError: Attempted "
                    f"to process {amount} VND."
                )
                print(
                    "Lỗi: Số tiền giao dịch phải "
                    "lớn hơn 0."
                )

        elif choice == "2":
            print("\n--- CHUYỂN TIỀN ---")

            try:
                phone = input(
                    "Nhập số điện thoại người nhận: "
                )

                if not re.fullmatch(r"\d{10}", phone):
                    print(
                        "Lỗi: Số điện thoại phải "
                        "gồm 10 chữ số."
                    )
                    continue

                amount = int(
                    input("Nhập số tiền cần chuyển: ")
                )

                wallet.transfer(phone, amount)

                print(
                    f"\nChuyển tiền thành công "
                    f"tới số điện thoại {phone}."
                )
                print(
                    f"Số tiền đã chuyển: "
                    f"{amount:,} VND"
                )
                print(
                    f"Số dư còn lại: "
                    f"{wallet.balance:,} VND"
                )

            except ValueError:
                logging.error(
                    "ValueError: Invalid numeric "
                    "input for transfer."
                )
                print("Lỗi: Vui lòng nhập số tiền hợp lệ.")

            except InvalidAmountError:
                logging.error(
                    f"InvalidAmountError: Attempted "
                    f"to process {amount} VND."
                )
                print(
                    "Lỗi: Số tiền giao dịch phải "
                    "lớn hơn 0."
                )

            except InsufficientBalanceError:
                logging.error(
                    f"InsufficientBalanceError: "
                    f"Attempted to transfer {amount} VND "
                    f"with balance {wallet.balance} VND."
                )
                print(
                    "\nGiao dịch thất bại: "
                    "Số dư của bạn không đủ."
                )
                print(
                    f"Số dư hiện tại: "
                    f"{wallet.balance:,} VND"
                )

        elif choice == "3":
            print("\n--- SỐ DƯ VÍ MOMO ---")
            print(
                f"Số dư hiện tại: "
                f"{wallet.show_balance():,} VND"
            )

        elif choice == "4":
            logging.info("System shutdown")
            print("Cảm ơn bạn đã sử dụng dịch vụ")
            break

        else:
            print("Lựa chọn không hợp lệ.")

if __name__ == "__main__":
    main()