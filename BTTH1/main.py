from model import BaseAccount, SavingsAccount, CreditAccount, HybridAccount

def open_new_account(accounts):
    """
    Chức năng 1: Mở tài khoản mới.
    Lựa chọn loại tài khoản và tự động chuẩn hóa thông tin qua lớp đối tượng.
    """
    print("--- CHỌN LOẠI TÀI KHOẢN ---")
    print("1. Savings Account (Tài khoản Tiết kiệm)")
    print("2. Credit Account (Tài khoản Tín dụng)")
    print("3. Hybrid Account (Tài khoản Đa năng)")
    
    type_choice = input("Chọn loại tài khoản (1-3): ").strip()
    if type_choice not in ['1', '2', '3']:
        print("Lựa chọn loại tài khoản không hợp lệ!")
        return None

    account_number = input("Nhập số tài khoản 10 chữ số: ").strip()
    
    if not BaseAccount.validate_account_number(account_number):
        print("Số tài khoản không hợp lệ! Phải gồm đúng 10 chữ số.")
        return None

    for acc in accounts:
        if acc.account_number == account_number:
            print("Lỗi: Số tài khoản này đã tồn tại trên hệ thống core banking!")
            return None

    account_name = input("Nhập tên chủ tài khoản: ").strip()
    
    new_acc = None
    if type_choice == '1':
        try:
            rate_input = input("Nhập lãi suất năm (ví dụ 0.05): ").strip()
            interest_rate = float(rate_input) if rate_input else 0.05
        except ValueError:
            print("Lãi suất không hợp lệ, áp dụng mặc định 5%.")
            interest_rate = 0.05
        
        new_acc = SavingsAccount(account_number, account_name, initial_balance=0, interest_rate=interest_rate)
        print("\nMở tài khoản Tiết kiệm thành công!")
        
    elif type_choice == '2':
        new_acc = CreditAccount(account_number, account_name, initial_balance=0, credit_limit=20000000)
        print("Mở tài khoản Tín dụng thành công!")
        
    elif type_choice == '3':
        new_acc = HybridAccount(account_number, account_name, initial_balance=0, interest_rate=0.05)
        print("Mở tài khoản Đa năng thành công!")

    if new_acc:
        accounts.append(new_acc)
        print(f"Chủ tài khoản: {new_acc.account_name}")
        return new_acc
        
    return None


def view_account_info(current_account):
    """
    Chức năng 2: Xem thông tin chi tiết tài khoản hiện tại & In danh sách MRO.
    """
    if not current_account:
        print("Hệ thống chưa có thông tin tài khoản. Vui lòng mở tài khoản ở Chức năng 1 trước.")
        return

    print("\n--- THÔNG TIN TÀI KHOẢN HIỆN TẠI ---")
    print(f"Loại tài khoản: {current_account.__class__.__name__}")
    print(f"Ngân hàng: {current_account.bank_name}")
    print(f"Số tài khoản: {current_account.account_number}")
    print(f"Chủ tài khoản: {current_account.account_name}")
    print(f"Số dư: {current_account.balance:,} VND")

    if hasattr(current_account, 'interest_rate'):
        print(f"Lãi suất: {current_account.interest_rate * 100:.1f}% / năm")
        
    if hasattr(current_account, 'credit_limit'):
        print(f"Hạn mức tín dụng: {current_account.credit_limit:,} VND")

    print("\n[MRO - Thứ tự phân giải phương thức]:")
    mro_names = [cls.__name__ for cls in current_account.__class__.__mro__]
    print(" -> ".join(mro_names))


def process_transaction(current_account):
    """
    Chức năng 3: Giao dịch Nạp / Rút tiền & Tính điểm thưởng.
    Ứng dụng Đa hình (Polymorphism) và Duck Typing.
    """
    if not current_account:
        print("Hệ thống chưa có thông tin tài khoản. Vui lòng mở tài khoản ở Chức năng 1 trước.")
        return

    print("\n--- GIAO DỊCH NẠP / RÚT TIỀN ---")
    print("1. Nạp tiền")
    print("2. Rút tiền")
    
    trans_choice = input("Chọn giao dịch (1-2): ").strip()
    if trans_choice not in ['1', '2']:
        print("Lựa chọn không hợp lệ!")
        return

    try:
        if trans_choice == '1':
            amount = int(input("Nhập số tiền nạp: ").strip())
        else:
            amount = int(input("Nhập số tiền cần rút: ").strip())
            
        if amount <= 0:
            print("Lỗi: Số tiền giao dịch phải lớn hơn 0!")
            return
    except ValueError:
        print("Lỗi: Vui lòng nhập số tiền hợp lệ!")
        return

    if trans_choice == '1':
        success = current_account.deposit(amount)
        if success:
            print("Nạp tiền thành công!")
            
            # Duck Typing: Kiểm tra object có thuộc tính/hàm hoàn tiền không (không cần biết nó là class gì)
            if hasattr(current_account, 'cashback_reward'):
                current_account.cashback_reward(amount)
                
            print(f"Số dư mới: {current_account.balance:,} VND")
            
    elif trans_choice == '2':
        success = current_account.withdraw(amount)
        if success:
            if current_account.__class__.__name__ == 'CreditAccount':
                print("Rút tiền thành công! (Sử dụng hạn mức thấu chi)")
            else:
                print("Rút tiền thành công!")
                
            print(f"Số tiền rút: {amount:,} VND")
            print(f"Số dư hiện tại: {current_account.balance:,} VND")


def apply_periodic_interest(current_account):
    """
    Chức năng 4: Tích lũy / Áp dụng lãi suất định kỳ.
    Kiểm tra tính chất tiết kiệm thông qua kế thừa trước khi thực thi.
    """
    if not current_account:
        print("Hệ thống chưa có thông tin tài khoản. Vui lòng mở tài khoản ở Chức năng 1 trước.")
        return

    print("--- TÍNH LÃI ĐỊNH KỲ ---")
    
    if hasattr(current_account, 'apply_interest'):
        # Lưu lại số dư cũ để hiển thị
        balance_before = current_account.balance
        interest_rate = current_account.interest_rate
        
        interest_earned = current_account.apply_interest()
        
        print(f"Số dư trước tính lãi: {balance_before:,} VND")
        print(f"Lãi suất năm: {interest_rate * 100:.1f}%")
        print(f"Tiền lãi nhận được: +{interest_earned:,} VND")
        print(f"Số dư mới sau khi cộng lãi: {current_account.balance:,} VND")
    else:
        print("Lỗi: Tài khoản Tín dụng không hỗ trợ tính năng sinh lời định kỳ!")


def compare_and_merge_accounts(current_account, accounts):
    """
    Chức năng 5: Kiểm tra tính năng gộp tài khoản & So sánh.
    Minh họa kỹ thuật Operator Overloading (__add__, __lt__).
    """
    
    if not current_account:
        print("Hệ thống chưa có thông tin tài khoản. Vui lòng mở tài khoản ở Chức năng 1 trước.")
        return
        
    if len(accounts) < 2:
        print("Hệ thống cần ít nhất 2 tài khoản để thực hiện so sánh. Vui lòng tạo thêm tài khoản mới!")
        return

    print("--- ĐỒNG BỘ & SO SÁNH TÀI KHOẢN (OPERATOR OVERLOADING) ---")
    print(f"Tài khoản hiện tại (A): {current_account.account_name} (Số dư: {current_account.balance:,} VND)")
    
    target_number = input("Chọn số tài khoản đối ứng (B) từ danh sách hệ thống: ").strip()
    
    if target_number == current_account.account_number:
        print("Lỗi: Không thể chọn trùng với tài khoản hiện tại (A)!")
        return
        
    target_acc = None
    for acc in accounts:
        if acc.account_number == target_number:
            target_acc = acc
            break
            
    if not target_acc:
        print("Lỗi: Không tìm thấy số tài khoản này trong hệ thống!")
        return
        
    print(f"Thông tin tài khoản (B): {target_acc.account_number} ({target_acc.account_name} - Số dư: {target_acc.balance:,} VND)")
    
    
    if current_account < target_acc:
        compare_result = "NHỎ HƠN"
    elif target_acc < current_account:
        compare_result = "LỚN HƠN"
    else:
        compare_result = "BẰNG"
        
    print(f"[Kết quả So sánh (__lt__)]: Số dư tài khoản A {compare_result} số dư tài khoản B.")
    
    total_balance = current_account + target_acc
    print(f"[Kết quả Tổng hợp (__add__)]: Tổng số tiền sở hữu của cả 2 tài khoản là: {total_balance:,} VND.")

from model import VNPayGateway, ViettelMoneyGateway 

def process_payment(payment_gateway, account, amount):
    """
    Hàm toàn cục minh chứng Duck Typing và Xử lý Bẫy 4.
    Không cần biết payment_gateway thuộc class nào, chỉ quan tâm nó có hàm execute_pay hay không.
    """
    try:
        success = payment_gateway.execute_pay(account, amount)
        if success:
            print("Xác thực thanh toán bằng Duck Typing thành công!")
            print(f"Tài khoản đã thanh toán hóa đơn giá trị: {amount:,} VND.")
            print(f"Số dư mới: {account.balance:,} VND.")
    except AttributeError:
        # Bẫy 4: Sai lệch phương thức trong Duck Typing
        print("Lỗi: Cổng thanh toán không hợp lệ hoặc chưa được tích hợp.")


def handle_bill_payment(current_account):
    if not current_account:
        print("Hệ thống chưa có thông tin tài khoản. Vui lòng mở tài khoản ở Chức năng 1 trước.")
        return

    print("--- THANH TOÁN HÓA ĐƠN QUA CỔNG TRUNG GIAN ---")
    print("1. Thanh toán qua VNPay")
    print("2. Thanh toán qua Viettel Money")
    
    gw_choice = input("Chọn cổng thanh toán (1-2): ").strip()
    
    if gw_choice == '1':
        gateway = VNPayGateway()
    elif gw_choice == '2':
        gateway = ViettelMoneyGateway()
    else:
        print("Lựa chọn cổng thanh toán không hợp lệ!")
        return
        
    try:
        amount = int(input("Nhập số tiền hóa đơn: ").strip())
        if amount <= 0:
            print("Lỗi: Số tiền thanh toán phải lớn hơn 0!")
            return
    except ValueError:
        print("Lỗi: Vui lòng nhập số hợp lệ!")
        return
        
    # Truyền object gateway vào hàm toàn cục
    process_payment(gateway, current_account, amount)



def main():
    accounts = []
    current_account = None
    
    while True:
        print("===== VIETCOMBANK DIGIBANK PRO SIMULATOR =====")
        print("1. Mở tài khoản mới (Chọn loại tài khoản)")
        print("2. Xem thông tin & Kiểm tra thứ tự kế thừa (MRO)")
        print("3. Giao dịch Nạp / Rút tiền & Tính điểm thưởng (Đa hình)")
        print("4. Tích lũy / Áp dụng lãi suất định kỳ")
        print("5. Kiểm tra tính năng gộp tài khoản & So sánh (Overloading)")
        print("6. Thanh toán hóa đơn qua Cổng trung gian (Duck Typing)")
        print("7. Thoát chương trình")
        print("==============================================")
        
        choice = input("Chọn chức năng (1-7): ").strip()
        
        if choice == '1':
            current_account = open_new_account(accounts)
        elif choice == '2':
            view_account_info(current_account)
        elif choice == '3':
            process_transaction(current_account)
        elif choice == '4':
            apply_periodic_interest(current_account)
        elif choice == '5':
            compare_and_merge_accounts(current_account, accounts)
        elif choice == '7':
            print("Cảm ơn bạn đã sử dụng Vietcombank Digibank Pro Simulator!")
            break
        else:
            print("Chức năng đang phát triển hoặc lựa chọn không hợp lệ.")

if __name__ == "__main__":
    main()