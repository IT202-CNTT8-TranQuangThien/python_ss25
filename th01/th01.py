class BankAccount:
    bank_name = 'Vietcombank'
    transaction_fee = 2000

    def __init__(self, account_number: str, account_name: str):
        self.__account_number = account_number
        self.account_name = account_name
        self.__balance = 0

    @property
    def balance(self):
        return self.__balance

    @property
    def account_name(self):
        return self.__account_name

    @account_name.setter
    def account_name(self, new_name: str):
        if isinstance(new_name, str):
            cleaned_name = " ".join(new_name.split())
            self.__account_name = cleaned_name.upper()
        else:
            raise ValueError("Tên tài khoản phải là một chuỗi ký tự.")

    @property
    def account_number(self):
        return self.__account_number

    @staticmethod
    def validate_account_number(account_number: str) -> bool:
        if isinstance(account_number, str) and account_number.isdigit() and len(account_number) == 10:
            return True
        return False

    @classmethod
    def update_transaction_fee(cls, new_fee: int):
        if isinstance(new_fee, (int, float)) and new_fee >= 0:
            cls.transaction_fee = new_fee
            print(f"[{cls.bank_name}] Phí giao dịch hệ thống đã được cập nhật thành: {new_fee:,} VND")
        else:
            print("Phí giao dịch mới không hợp lệ.")

    def deposit(self, amount: int):
        if amount > 0:
            self.__balance += amount
            print(f"Nạp thành công: +{amount:,} VND vào tài khoản {self.__account_number}")
        else:
            print("Số tiền nạp phải lớn hơn 0.")

    def withdraw(self, amount: int):
        total_deduction = amount + BankAccount.transaction_fee

        if amount <= 0:
            print("Số tiền muốn rút phải lớn hơn 0.")
            return

        if self.__balance >= total_deduction:
            self.__balance -= total_deduction
            print(f"Rút thành công: {amount:,} VND (Phí: {BankAccount.transaction_fee:,} VND).")
        else:
            print(f"Giao dịch thất bại: Số dư không đủ để thanh toán {total_deduction:,} VND "
                  f"(Số tiền rút: {amount:,} VND + Phí: {BankAccount.transaction_fee:,} VND).")

    def display_info(self):
        print("-" * 40)
        print(f"NGÂN HÀNG:          {BankAccount.bank_name}")
        print(f"Số tài khoản:       {self.__account_number}")
        print(f"Chủ tài khoản:      {self.account_name}")
        print(f"Số dư hiện tại:     {self.__balance:,} VND")
        print("-" * 40)


if __name__ == "__main__":
    stk_hop_le = "0123456789"
    stk_sai = "01234abc"
    print(f"STK {stk_hop_le} hợp lệ? -> {BankAccount.validate_account_number(stk_hop_le)}")
    print(f"STK {stk_sai} hợp lệ? -> {BankAccount.validate_account_number(stk_sai)}")

    account = BankAccount("0071001234", "   nguyen   van    A  ")
    account.display_info()

    account.account_name = "  tran   thi   b   "
    print(f"Tên sau khi cập nhật bằng setter: {account.account_name}")

    try:
        account.balance = 5000000
    except AttributeError as e:
        print(f"\n[LỖI ĐÓNG GÓI CHÍNH XÁC]: {e}")

    print("\n--- Tiến hành nạp tiền ---")
    account.deposit(100000)
    account.display_info()

    print("\n--- Tiến hành rút tiền lần 1 (Đủ số dư) ---")
    account.withdraw(50000)
    account.display_info()

    print("\n--- Tiến hành rút tiền lần 2 (Không đủ số dư) ---")
    account.withdraw(50000)

    print("\n--- Cập nhật phí giao dịch hệ thống lên 5,000 VND ---")
    BankAccount.update_transaction_fee(5000)

    print("\n--- Tiến hành rút tiền lần 3 với phí mới ---")
    account.withdraw(40000)
    account.display_info()