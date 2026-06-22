from abc import ABC, abstractmethod

class BaseAccount(ABC):
    bank_name = "Vietcombank"

    def __init__(self, account_number, account_name, initial_balance=0):
        if not self.validate_account_number(account_number):
            raise ValueError("Số tài khoản không hợp lệ! Phải gồm đúng 10 chữ số.")
            
        self.account_number = account_number
        
        self.account_name = account_name 
        self.__balance = initial_balance

    @property
    def account_name(self):
        return self._account_name

    @account_name.setter
    def account_name(self, name):
        """Tự động chuẩn hóa Tên: In hoa, xóa khoảng trắng thừa ở hai đầu và giữa các từ"""
        cleaned_name = " ".join(name.strip().split())
        self._account_name = cleaned_name.upper()

    @property
    def balance(self):
        return self.__balance

    def _update_balance(self, amount):
        self.__balance += amount

    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass

    def __add__(self, other):
        if isinstance(other, BaseAccount):
            return self.balance + other.balance
        return NotImplemented

    def __lt__(self, other):
        if isinstance(other, BaseAccount):
            return self.balance < other.balance
        return NotImplemented

    @staticmethod
    def validate_account_number(account_number):
        return isinstance(account_number, str) and len(account_number) == 10 and account_number.isdigit()

    @classmethod
    def update_bank_name(cls, new_name):
        cls.bank_name = new_name


# CẬP NHẬT THAM SỐ KHỞI TẠO CHO CÁC LỚP CON 

class SavingsAccount(BaseAccount):
    def __init__(self, account_number, account_name, initial_balance=0, interest_rate=0.05):
        super().__init__(account_number, account_name, initial_balance)
        self.interest_rate = interest_rate

    def deposit(self, amount):
        if amount <= 0: return False
        self._update_balance(amount)
        return True

    def withdraw(self, amount):
        if amount <= 0: return False
        penalty_fee = int(amount * 0.02)
        total_deduction = amount + penalty_fee
        if self.balance < total_deduction:
            print(f"Lỗi: Số dư không đủ! Cần {total_deduction:,}đ.")
            return False
        self._update_balance(-total_deduction)
        return True

    def apply_interest(self):
        interest_earned = int(self.balance * self.interest_rate)
        if interest_earned > 0:
            self._update_balance(interest_earned)
        return interest_earned


class CreditAccount(BaseAccount):
    def __init__(self, account_number, account_name, initial_balance=0, credit_limit=20000000):
        super().__init__(account_number, account_name, initial_balance)
        self.credit_limit = credit_limit

    def deposit(self, amount):
        if amount <= 0: return False
        self._update_balance(amount)
        return True

    def withdraw(self, amount):
        if amount <= 0: return False
        if self.balance - amount < -self.credit_limit:
            print("Lỗi: Vượt quá hạn mức thấu chi cho phép.")
            return False
        self._update_balance(-amount)
        return True
    


class DigitalPremiumMixin:
    def cashback_reward(self, amount):
        if amount > 5000000:
            cashback = int(amount * 0.01)
            if hasattr(self, '_update_balance'):
                self._update_balance(cashback)
                print(f">> [ƯU ĐÃI PREMIUM] Hoàn tiền 1%: +{cashback:,}đ.")
                return cashback
        return 0


class HybridAccount(SavingsAccount, DigitalPremiumMixin):
    def __init__(self, account_number, account_name, initial_balance=0, interest_rate=0.05):
        super().__init__(account_number, account_name, initial_balance, interest_rate)

class VNPayGateway:
    def execute_pay(self, account, amount):
        print(f"[Hệ thống VNPay]: Đang kết nối tới tài khoản {account.account_number}...")
        return account.withdraw(amount)

class ViettelMoneyGateway:
    def execute_pay(self, account, amount):
        print(f"[Hệ thống Viettel Money]: Đang kết nối tới tài khoản {account.account_number}...")
        return account.withdraw(amount)



        
    