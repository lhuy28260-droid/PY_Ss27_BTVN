from abc import ABC, abstractmethod

class BaseProduct(ABC):
    warehouse_name = "Amazon Logistics"
    base_storage_fee = 5000

    def __init__(self, product_code, product_name):
        if not self.validate_product_code(product_code):
            # Khớp với thông báo lỗi trên UI mẫu
            raise ValueError("Mã sản phẩm không hợp lệ! Phải gồm đúng 10 ký tự.")
            
        self.product_code = product_code
        # Kích hoạt Setter để tự động chuẩn hóa tên
        self.product_name = product_name 
        self.__stock_quantity = 0

    # --- SETTER & GETTER CHUẨN HÓA TÊN SẢN PHẨM ---
    @property
    def product_name(self):
        return self._product_name

    @product_name.setter
    def product_name(self, name):
        """Tự động chuẩn hóa: In hoa, xóa khoảng trắng thừa ở hai đầu và giữa các từ"""
        cleaned_name = " ".join(name.strip().split())
        self._product_name = cleaned_name.upper()

    @property
    def stock_quantity(self):
        return self.__stock_quantity

    def _update_stock(self, amount):
        self.__stock_quantity += amount

    @abstractmethod
    def import_stock(self, quantity):
        pass

    @abstractmethod
    def export_stock(self, quantity):
        pass

    def __add__(self, other):
        if isinstance(other, BaseProduct):
            return self.stock_quantity + other.stock_quantity
        return NotImplemented

    def __lt__(self, other):
        if isinstance(other, BaseProduct):
            return self.stock_quantity < other.stock_quantity
        return NotImplemented

    @staticmethod
    def validate_product_code(product_code):
        # Kiểm tra mã bắt đầu bằng chữ cái và đủ 10 ký tự
        return isinstance(product_code, str) and len(product_code) == 10 and product_code[0].isalpha()

    @classmethod
    def update_warehouse_name(cls, new_name):
        cls.warehouse_name = new_name


class ColdStorageProduct(BaseProduct):
    def __init__(self, product_code, product_name, required_temperature):
        super().__init__(product_code, product_name)
        self.required_temperature = required_temperature

    def import_stock(self, quantity):
        if quantity <= 0: return False
        self._update_stock(quantity)
        return True

    def export_stock(self, quantity):
        if quantity <= 0: return False
        total_deduction = quantity + (quantity * 0.05)
        if self.stock_quantity < total_deduction:
            print(f"Lỗi: Không đủ hàng tồn kho! Hệ thống cần {total_deduction} đơn vị (bao gồm 5% hao hụt).")
            return False
        self._update_stock(-total_deduction)
        return True

    def apply_cooling_cost(self):
        return self.stock_quantity * self.base_storage_fee * 1.5


class HazardousProduct(BaseProduct):
    def __init__(self, product_code, product_name, max_safety_limit):
        super().__init__(product_code, product_name)
        self.max_safety_limit = max_safety_limit

    def import_stock(self, quantity):
        if quantity <= 0: return False
        
        if self.stock_quantity + quantity > self.max_safety_limit:
            # Cập nhật câu chữ cho chuẩn xác với mẫu thiết kế
            print(f"Giao dịch thất bại! Số lượng nhập vào khiến tồn kho vượt quá hạn mức an toàn cho phép (Tối đa: {self.max_safety_limit}).")
            return False
            
        self._update_stock(quantity)
        return True

    def export_stock(self, quantity):
        if quantity <= 0: return False
        if self.stock_quantity < quantity:
            print("Lỗi: Không đủ hàng tồn kho!")
            return False
        self._update_stock(-quantity)
        return True


class HybridPremiumProduct(ColdStorageProduct, HazardousProduct):
    def __init__(self, product_code, product_name, required_temperature, max_safety_limit):
        # Tránh xung đột tham số trong đa kế thừa (MRO)
        BaseProduct.__init__(self, product_code, product_name)
        self.required_temperature = required_temperature
        self.max_safety_limit = max_safety_limit

    def import_stock(self, quantity):
        return HazardousProduct.import_stock(self, quantity)

    def export_stock(self, quantity):
        return ColdStorageProduct.export_stock(self, quantity)
    
# ======================================================================
# CÁC CLASS ĐỐI TÁC VẬN CHUYỂN ĐỘC LẬP (DUCK TYPING)
# ======================================================================
class FedExCarrier:
    def ship_package(self, product, quantity):
        print(f"[Hệ thống FedEx]: Đang tiếp nhận mã sản phẩm {product.product_code}...")
        # Gọi hàm xuất kho đa hình của product
        return product.export_stock(quantity)

class DHLCarrier:
    def ship_package(self, product, quantity):
        print(f"[Hệ thống DHL]: Đang tiếp nhận mã sản phẩm {product.product_code}...")
        return product.export_stock(quantity)