import logging

# Cấu hình Logging theo yêu cầu
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# --- DỮ LIỆU MẶC ĐỊNH ---
DRINK_MENU = {
    "P1": {"name": "Phin Sữa Đá", "price": 35000},
    "F1": {"name": "Freeze Trà Xanh", "price": 55000},
    "T1": {"name": "Trà Sen Vàng", "price": 45000}
}

# --- CUSTOM EXCEPTIONS (Bẫy lỗi tự định nghĩa) ---
class ItemNotFoundError(Exception):
    """Lỗi ném ra khi mã đồ uống không tồn tại trong thực đơn."""
    pass

class InvalidQuantityError(Exception):
    """Lỗi ném ra khi số lượng nhập vào nhỏ hơn hoặc bằng 0."""
    pass

# --- LOGIC NGHIỆP VỤ ---
def add_to_order(drink_code, quantity, order):
    """
    Xử lý logic thêm món vào giỏ hàng.
    Kiểm tra tính hợp lệ của mã đồ uống và số lượng, ném ra lỗi tương ứng nếu vi phạm.
    """
    if drink_code not in DRINK_MENU:
        raise ItemNotFoundError(drink_code)
    
    if quantity <= 0:
        raise InvalidQuantityError(quantity)

    # Nếu hợp lệ, thêm vào giỏ
    item_info = DRINK_MENU[drink_code]
    order.append({
        "code": drink_code,
        "name": item_info["name"],
        "price": item_info["price"],
        "quantity": quantity
    })

def calculate_total(order):
    """Tính tổng tiền của toàn bộ giỏ hàng."""
    return sum(item["price"] * item["quantity"] for item in order)

# --- CÁC HÀM XỬ LÝ GIAO DIỆN CLI ---
def display_menu():
    """Hiển thị thực đơn đồ uống."""
    print("\n--- THỰC ĐƠN HIGHLANDS COFFEE ---")
    for code, info in DRINK_MENU.items():
        print(f"[{code}] - {info['name']} - {info['price']:,} VNĐ")

def handle_add_item(order):
    """Giao diện nhập liệu để thêm món vào giỏ."""
    print("\n--- THÊM MÓN VÀO GIỎ ---")
    drink_code = input("Nhập mã đồ uống: ").strip().upper()
    quantity_str = input("Nhập số lượng: ").strip()

    # Bẫy 1: Lỗi nhập chữ thay vì số
    try:
        quantity = int(quantity_str)
    except ValueError:
        logging.error("ValueError - Invalid quantity input")
        print("Vui lòng nhập số lượng là một số nguyên!")
        return

    # Gọi logic xử lý và bắt bẫy lỗi 2, 3
    try:
        add_to_order(drink_code, quantity, order)
        logging.info(f"Added {quantity} of {drink_code} to order")
        print(f"Đã thêm {quantity} x {DRINK_MENU[drink_code]['name']} vào giỏ hàng.")
    except ItemNotFoundError as e:
        logging.warning(f"ItemNotFoundError - Code: {e}")
        print("Mã đồ uống không hợp lệ, vui lòng kiểm tra lại thực đơn!")
    except InvalidQuantityError as e:
        logging.warning(f"InvalidQuantityError - Quantity: {e}")
        print("Số lượng phải lớn hơn 0!")

def view_cart(order):
    """Hiển thị giỏ hàng và tính tổng tiền."""
    if not order:
        print("\nGiỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        return

    print("\n--- GIỎ HÀNG HIỆN TẠI ---")
    print(f"{'Mã SP':<5} | {'Tên đồ uống':<20} | {'Đơn giá':<8} | {'Số lượng':<8} | {'Thành tiền'}")
    print("-" * 64)
    
    for item in order:
        line_total = item["price"] * item["quantity"]
        print(f"{item['code']:<5} | {item['name']:<20} | {item['price']:,} | {item['quantity']:<8} | {line_total:,} VNĐ")
    
    print("-" * 64)
    print(f"Tổng tiền cần thanh toán: {calculate_total(order):,} VNĐ")

def handle_checkout(order):
    """Thực hiện quy trình thanh toán và xóa giỏ hàng."""
    if not order:
        print("\nGiỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        return

    print("\n--- THANH TOÁN ---")
    total_amount = calculate_total(order)
    print(f"Tổng tiền cần thanh toán: {total_amount:,} VNĐ")
    
    confirm = input(f"Xác nhận thanh toán {total_amount:,} VNĐ? (y/n): ").strip().lower()
    if confirm == 'y':
        print("Thanh toán thành công.")
        logging.info("Checkout successful")
        print("Giỏ hàng đã được làm trống.")
        order.clear()
    elif confirm == 'n':
        print("Đã hủy thao tác thanh toán. Quay lại menu chính.")
    else:
        print("Lựa chọn không hợp lệ. Thanh toán đã bị hủy.")

def print_main_menu():
    """In giao diện Menu chính."""
    print("\n========== HIGHLANDS MINI POS ==========")
    print("1. Xem thực đơn")
    print("2. Thêm món vào giỏ")
    print("3. Xem giỏ hàng & Tính tổng tiền")
    print("4. Thanh toán & Xóa giỏ hàng")
    print("5. Thoát ca làm việc")
    print("========================================")

def main():
    """Hàm chạy chương trình chính."""
    current_order = []
    
    while True:
        print_main_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == '1':
            display_menu()
        elif choice == '2':
            handle_add_item(current_order)
        elif choice == '3':
            view_cart(current_order)
        elif choice == '4':
            handle_checkout(current_order)
        elif choice == '5':
            logging.info("Cashier logged out. System shutdown.")
            print("Đã thoát ca làm việc. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.")

if __name__ == "__main__":
    main()