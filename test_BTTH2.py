import unittest
from BTTH2 import calculate_total, add_to_order, InvalidQuantityError, ItemNotFoundError

class TestHighlandsPOS(unittest.TestCase):
    
    def test_calculate_total(self):
        """Kiểm tra xem hàm tính tổng tiền có cộng đúng chuẩn không."""
        # Tạo một giỏ hàng giả (Mock list)
        mock_order = [
            {"code": "P1", "name": "Phin Sữa Đá", "price": 35000, "quantity": 2},     # 70,000
            {"code": "F1", "name": "Freeze Trà Xanh", "price": 55000, "quantity": 1}   # 55,000
        ]
        
        # Chạy logic hàm calculate_total
        result = calculate_total(mock_order)
        
        # 70,000 + 55,000 = 125,000
        self.assertEqual(result, 125000)

    def test_invalid_quantity(self):
        """Kiểm tra hàm có ném ra lỗi InvalidQuantityError khi số lượng âm hay không."""
        mock_order = []
        
        # Dùng assertRaises để đảm bảo Exception được ném ra chính xác
        with self.assertRaises(InvalidQuantityError):
            add_to_order("T1", -1, mock_order)
            
    def test_item_not_found(self):
        """(Tùy chọn) Kiểm tra bắt lỗi mã món sai."""
        mock_order = []
        
        with self.assertRaises(ItemNotFoundError):
            add_to_order("A1", 1, mock_order)

if __name__ == '__main__':
    unittest.main()