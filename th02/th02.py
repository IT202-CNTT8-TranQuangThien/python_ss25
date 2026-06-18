class NetflixAccount:
    platform_name = "Netflix"
    max_profiles = 5

    def __init__(self, email: str):
        self.email = email
        self.__password = ""
        self.__plan = "Basic"
        self.profiles = []

    @property
    def password(self):
        return "********"

    @password.setter
    def password(self, new_password: str):
        if len(new_password) < 6:
            raise ValueError("Mật khẩu quá ngắn! Phải có ít nhất 6 ký tự.")
        self.__password = new_password

    @property
    def plan(self):
        return self.__plan

    @staticmethod
    def validate_email(email: str) -> bool:
        if "@" in email and "." in email:
            return True
        return False

    @classmethod
    def update_max_profiles(cls, new_limit: int):
        cls.max_profiles = new_limit

    def add_profile(self, profile_name: str):
        if len(self.profiles) >= NetflixAccount.max_profiles:
            print(f"Thất bại: Đã đạt giới hạn số lượng Profile ({NetflixAccount.max_profiles}) trên tài khoản này.")
        else:
            self.profiles.append(profile_name)
            print(f"Đã thêm người xem: {profile_name}")

    def upgrade_plan(self, new_plan: str):
        if new_plan in ["Basic", "Standard", "Premium"]:
            self.__plan = new_plan
            print(f"Nâng cấp gói cước thành công thành: {new_plan}")
        else:
            print("Gói cước không hợp lệ! Chỉ chọn Basic, Standard, hoặc Premium.")

    def display_info(self):
        print("\n--- THÔNG TIN TÀI KHOẢN ---")
        print(f"Nền tảng:      {NetflixAccount.platform_name}")
        print(f"Email:         {self.email}")
        print(f"Mật khẩu:      {self.password}")
        print(f"Gói cước:      {self.plan}")
        print(f"Người xem:     {', '.join(self.profiles) if self.profiles else 'Chưa có'}")
        print("-" * 27)


def main():
    current_account = None

    while True:
        print("\n===== NETFLIX ACCOUNT MANAGER =====")
        print("1. Đăng ký tài khoản mới")
        print("2. Xem thông tin tài khoản")
        print("3. Thêm người xem")
        print("4. Nâng cấp gói cước")
        print("5. Cập nhật chính sách Netflix")
        print("6. Thoát chương trình")
        print("===================================")

        choice = input("Chọn chức năng (1-6): ")

        if choice == "1":
            email = input("Nhập Email: ")
            if not NetflixAccount.validate_email(email):
                print("Lỗi: Email không hợp lệ, vui lòng chứa ký tự '@' và '.'")
                continue

            password = input("Nhập Mật khẩu (tối thiểu 6 ký tự): ")
            try:
                account = NetflixAccount(email)
                account.password = password
                current_account = account
                print("Đăng ký tài khoản Netflix thành công!")
            except ValueError as e:
                print(f"Lỗi bảo mật: {e}")

        elif choice in ["2", "3", "4"]:
            if current_account is None:
                print("Cảnh báo: Vui lòng đăng ký tài khoản trước (Chức năng 1).")
                continue

            if choice == "2":
                current_account.display_info()

            elif choice == "3":
                name = input("Nhập tên người xem mới: ")
                current_account.add_profile(name)

            elif choice == "4":
                print("Các gói cước hiện có: Basic, Standard, Premium")
                new_plan = input("Nhập gói cước bạn muốn chọn: ")
                current_account.upgrade_plan(new_plan)

        elif choice == "5":
            try:
                new_limit = int(input("Nhập số lượng Profile tối đa mới cho toàn hệ thống: "))
                if new_limit > 0:
                    NetflixAccount.update_max_profiles(new_limit)
                    print(f"Đã cập nhật giới hạn Profile toàn hệ thống thành [{new_limit}].")
                else:
                    print("Số lượng phải lớn hơn 0.")
            except ValueError:
                print("Vui lòng nhập một số nguyên hợp lệ.")

        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng dịch vụ Netflix. Tạm biệt!")
            break
        else:
            print("Chức năng không hợp lệ, vui lòng chọn lại từ 1 đến 6.")


if __name__ == "__main__":
    main()