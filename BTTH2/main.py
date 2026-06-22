from models import BaseProduct, ColdStorageProduct, HazardousProduct, HybridPremiumProduct

def register_new_product(products):
    """Chức năng 1: Đăng ký mã hàng hóa mới"""
    print("\n--- CHỌN LOẠI SẢN PHẨM KHỞI TẠO ---")
    print("1. Cold Storage Product (Hàng Đông Lạnh)")
    print("2. Hazardous Product (Hàng Nguy Hiểm)")
    print("3. Hybrid Premium Product (Hàng Lai Cao Cấp)")
    
    type_choice = input("Chọn loại sản phẩm (1-3): ").strip()
    if type_choice not in ['1', '2', '3']:
        print("Lựa chọn không hợp lệ!")
        return None

    product_code = input("Nhập mã sản phẩm 10 ký tự: ").strip()
    
    # Static Method: Bẫy lỗi định dạng mã sản phẩm
    if not BaseProduct.validate_product_code(product_code):
        print("Mã sản phẩm không hợp lệ! Phải gồm đúng 10 ký tự.")
        return None

    # Kiểm tra trùng mã trong kho
    for prod in products:
        if prod.product_code == product_code:
            print("Lỗi: Mã sản phẩm này đã tồn tại trong hệ thống!")
            return None

    product_name = input("Nhập tên sản phẩm: ").strip()
    
    new_prod = None
    try:
        if type_choice == '1':
            temp = float(input("Nhập nhiệt độ bảo quản yêu cầu (độ C): ").strip())
            new_prod = ColdStorageProduct(product_code, product_name, temp)
            print("Đăng ký sản phẩm Đông Lạnh thành công!")
            
        elif type_choice == '2':
            limit = int(input("Nhập hạn mức lưu trữ an toàn (đơn vị): ").strip())
            new_prod = HazardousProduct(product_code, product_name, limit)
            print("Đăng ký sản phẩm Nguy Hiểm thành công!")
            
        elif type_choice == '3':
            temp = float(input("Nhập nhiệt độ bảo quản yêu cầu (độ C): ").strip())
            limit = int(input("Nhập hạn mức lưu trữ an toàn (đơn vị): ").strip())
            new_prod = HybridPremiumProduct(product_code, product_name, temp, limit)
            print("Đăng ký sản phẩm Lai Cao Cấp thành công!")
            
    except ValueError:
        print("Lỗi: Vui lòng nhập đúng định dạng số cho nhiệt độ hoặc hạn mức!")
        return None

    if new_prod:
        products.append(new_prod)
        # Thuộc tính product_name đã được tự động chuẩn hóa bằng Setter
        print(f"Tên sản phẩm: {new_prod.product_name}")
        return new_prod
        
    return None

def view_product_info(current_product):
    """
    Chức năng 2: Xem thông tin chi tiết sản phẩm hiện tại & In danh sách MRO.
    Sử dụng hasattr để kiểm tra thuộc tính động của từng Subclass.
    """
    # 1. Bẫy lỗi: Hệ thống chưa có thông tin sản phẩm
    if not current_product:
        print("\nHệ thống chưa có thông tin sản phẩm. Vui lòng đăng ký hàng hóa ở Chức năng 1 trước.")
        return

    # 2. Hiển thị thông tin cơ bản (Dùng chung cho mọi class BaseProduct)
    print("\n--- THÔNG TIN SẢN PHẨM HIỆN TẠI ---")
    print(f"Loại sản phẩm: {current_product.__class__.__name__}")
    print(f"Chuỗi kho: {current_product.warehouse_name}")
    print(f"Mã sản phẩm: {current_product.product_code}")
    print(f"Tên sản phẩm: {current_product.product_name}")
    print(f"Số lượng tồn kho: {current_product.stock_quantity} đơn vị")

    # 3. Hiển thị thông tin đặc thù của Subclass
    if hasattr(current_product, 'required_temperature'):
        print(f"Nhiệt độ yêu cầu: {current_product.required_temperature} độ C")
        
    if hasattr(current_product, 'max_safety_limit'):
        print(f"Hạn mức an toàn tối đa: {current_product.max_safety_limit} đơn vị")

    # 4. Trích xuất và hiển thị MRO (Method Resolution Order)
    print("\n[MRO - Thứ tự phân giải phương thức]:")
    # Lặp qua tuple __mro__ của class hiện tại để lấy tên từng class
    mro_names = [cls.__name__ for cls in current_product.__class__.__mro__]
    print(" -> ".join(mro_names))

def process_inventory_transaction(current_product):
    """
    Chức năng 3: Giao dịch Nhập / Xuất kho (Đa hình).
    Hành vi xử lý sẽ thay đổi linh hoạt dựa trên loại đối tượng đang active.
    """
    if not current_product:
        print("Hệ thống chưa có thông tin sản phẩm. Vui lòng đăng ký ở Chức năng 1 trước.")
        return

    print("--- GIAO DỊCH NHẬP / XUẤT KHO ---")
    print("1. Nhập kho")
    print("2. Xuất kho")
    
    trans_choice = input("Chọn giao dịch (1-2): ").strip()
    if trans_choice not in ['1', '2']:
        print("Lựa chọn không hợp lệ!")
        return

    try:
        if trans_choice == '1':
            qty = float(input("Nhập số lượng nhập kho: ").strip())
        else:
            qty = float(input("Nhập số lượng cần xuất: ").strip())
            
        if qty <= 0:
            print("Lỗi: Số lượng giao dịch phải lớn hơn 0!")
            return
    except ValueError:
        print("Lỗi: Vui lòng nhập số lượng hợp lệ!")
        return

    if trans_choice == '1':
        success = current_product.import_stock(qty)
        if success:
            print("Nhập kho thành công!")
            print(f"Số lượng tồn kho hiện tại: {current_product.stock_quantity} đơn vị")
            
    elif trans_choice == '2':
        success = current_product.export_stock(qty)
        if success:
            print("Xuất kho thành công!")
            
            # Kiểm tra xem sản phẩm có mang đặc tính đông lạnh không (Duck Typing)
            # để in ra biên lai chi tiết kèm 5% hao hụt
            if hasattr(current_product, 'required_temperature'):
                loss = qty * 0.05
                print(f"Số lượng yêu cầu: {qty:g} đơn vị")
                print(f"Số lượng hao hụt bảo quản (5%): {loss:g} đơn vị")
                print(f"Tổng số lượng khấu trừ trong kho: {qty + loss:g} đơn vị")
            else:
                print(f"Số lượng yêu cầu: {qty:g} đơn vị")
                print(f"Số lượng tồn kho hiện tại: {current_product.stock_quantity:g} đơn vị")

def calculate_cooling_cost(current_product):
    """
    Chức năng 4: Kiểm tra điều kiện bảo quản / Tính chi phí phụ trội.
    Kiểm tra tính chất đông lạnh của sản phẩm thông qua Duck Typing.
    """
    if not current_product:
        print("\nHệ thống chưa có thông tin sản phẩm. Vui lòng đăng ký ở Chức năng 1 trước.")
        return

    print("\n--- TÍNH PHÍ BẢO QUẢN ĐÔNG LẠNH ---")
    
    # Kiểm tra đối tượng có phương thức apply_cooling_cost hay không
    # (Chỉ ColdStorageProduct và HybridPremiumProduct mới pass qua điều kiện này)
    if hasattr(current_product, 'apply_cooling_cost'):
        cost = current_product.apply_cooling_cost()
        
        # In thông tin theo chuẩn giao diện UI
        print(f"Số lượng tồn kho hiện tại: {current_product.stock_quantity} đơn vị")
        print(f"Nhiệt độ yêu cầu: {current_product.required_temperature} độ C")
        print(f"Chi phí làm lạnh phát sinh trong ngày: +{cost:,.0f} VND")
    else:
        # Báo lỗi nếu là HazardousProduct thông thường
        print("Lỗi: Tính năng tính phí làm lạnh phụ trội không hỗ trợ cho loại sản phẩm này!")

def compare_and_merge_inventory(current_product, products):
    """
    Chức năng 5: Kiểm tra tính năng gộp lô hàng & So sánh tồn kho.
    Minh họa kỹ thuật Operator Overloading (__add__, __lt__).
    """
    # 1. Bẫy lỗi: Đảm bảo có đủ dữ liệu để so sánh
    if not current_product:
        print("\nHệ thống chưa có thông tin sản phẩm. Vui lòng đăng ký ở Chức năng 1 trước.")
        return
        
    if len(products) < 2:
        print("\nHệ thống cần ít nhất 2 mã sản phẩm để thực hiện so sánh. Vui lòng tạo thêm hàng hóa!")
        return

    print("\n--- ĐỒNG BỘ & SO SÁNH TỒN KHO (OPERATOR OVERLOADING) ---")
    print(f"Sản phẩm hiện tại (A): {current_product.product_name} (Tồn kho: {current_product.stock_quantity:g} đơn vị)")
    
    # Nhập mã sản phẩm B để đối chiếu
    target_code = input("Chọn sản phẩm đối ứng (B) từ danh sách: ").strip().upper()
    
    if target_code == current_product.product_code.upper():
        print("Lỗi: Không thể chọn trùng với mã sản phẩm hiện tại (A)!")
        return
        
    # Tìm kiếm sản phẩm B trong kho
    target_product = None
    for prod in products:
        if prod.product_code.upper() == target_code:
            target_product = prod
            break
            
    if not target_product:
        print("Lỗi: Không tìm thấy mã sản phẩm này trong hệ thống!")
        return
        
    # Hiển thị thông tin đối tượng B vừa tìm được
    print(f"Thông tin sản phẩm (B): {target_product.product_code} ({target_product.product_name} - Tồn kho: {target_product.stock_quantity:g} đơn vị)")
    
    # --- THỰC THI OPERATOR OVERLOADING ---
    
    # 1. Sử dụng nạp chồng toán tử so sánh (Hàm __lt__)
    if current_product < target_product:
        compare_result = "ÍT HƠN"
    elif target_product < current_product:
        compare_result = "NHIỀU HƠN"
    else:
        compare_result = "BẰNG"
        
    print(f"[Kết quả So sánh (__lt__)]: Tồn kho sản phẩm A {compare_result} tồn kho sản phẩm B.")
    
    # 2. Sử dụng nạp chồng toán tử cộng (Hàm __add__)
    # Hệ thống tự động trích xuất __stock_quantity của 2 Object và cộng lại với nhau
    total_stock = current_product + target_product
    print(f"[Kết quả Tổng hợp (__add__)]: Tổng số lượng tồn kho của cả 2 mã sản phẩm là: {total_stock:g} đơn vị.")


from models import FedExCarrier, DHLCarrier  # Import thêm 2 class này ở đầu file

def dispatch_to_carrier(carrier_agent, product, quantity):
    """
    Hàm toàn cục minh chứng Duck Typing.
    Không quan tâm carrier_agent thuộc class nào, miễn là có hàm ship_package.
    """
    try:
        # Thử gọi phương thức ship_package
        success = carrier_agent.ship_package(product, quantity)
        if success:
            print("Xác thực đối tác bằng Duck Typing thành công!")
            print(f"Đơn vị vận chuyển đã tiếp nhận đơn hàng số lượng: {quantity:g} đơn vị.")
            print(f"Số lượng tồn kho cập nhật: {product.stock_quantity:g} đơn vị.")
    except AttributeError:
        # Bẫy lỗi nếu truyền nhầm object không có phương thức ship_package
        print("Lỗi: Đối tác vận chuyển không hợp lệ hoặc chưa được tích hợp hệ thống.")

def handle_shipping(current_product):
    """Giao diện điều hướng Chức năng 6"""
    if not current_product:
        print("\nHệ thống chưa có thông tin sản phẩm. Vui lòng đăng ký ở Chức năng 1 trước.")
        return

    print("\n--- ĐIỀU PHỐI ĐƠN VỊ VẬN CHUYỂN NGOÀI ---")
    print("1. Vận chuyển qua đối tác FedEx")
    print("2. Vận chuyển qua đối tác DHL")
    
    carrier_choice = input("Chọn đối tác vận chuyển (1-2): ").strip()
    
    if carrier_choice == '1':
        carrier = FedExCarrier()
    elif carrier_choice == '2':
        carrier = DHLCarrier()
    else:
        print("Lựa chọn đối tác không hợp lệ!")
        return
        
    try:
        quantity = float(input("Nhập số lượng hàng hóa cần bàn giao: ").strip())
        if quantity <= 0:
            print("Lỗi: Số lượng vận chuyển phải lớn hơn 0!")
            return
    except ValueError:
        print("Lỗi: Vui lòng nhập số hợp lệ!")
        return
        
    # Truyền object carrier vào hàm toàn cục
    dispatch_to_carrier(carrier, current_product, quantity)

def main():
    products = []
    current_product = None
    
    while True:
        print("\n===== AMAZON INVENTORY SIMULATOR PRO =====")
        print("1. Đăng ký mã hàng hóa mới (Chọn loại sản phẩm)")
        print("2. Xem thông tin & Kiểm tra thứ tự kế thừa (MRO)")
        print("3. Giao dịch Nhập / Xuất kho (Đa hình)")
        print("4. Kiểm tra điều kiện bảo quản / Tính chi phí phụ trội")
        print("5. Kiểm tra tính năng gộp lô hàng & So sánh tồn kho (Overloading)")
        print("6. Điều phối vận chuyển qua Đối tác thứ ba (Duck Typing)")
        print("7. Thoát chương trình")
        print("==========================================")
        
        choice = input("Chọn chức năng (1-7): ").strip()
        
        if choice == '1':
            current_product = register_new_product(products)
        elif choice == '2':
            view_product_info(current_product)
        elif choice == '3':
            process_inventory_transaction(current_product)
        elif choice == '4':
            calculate_cooling_cost(current_product)
        elif choice == '5':
            compare_and_merge_inventory(current_product, products)
        elif choice == '6':
            handle_shipping(current_product)
        elif choice == '7':
            print("Đã đóng hệ thống Amazon Inventory Simulator Pro.")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại từ 1-7.")

if __name__ == "__main__":
    main()