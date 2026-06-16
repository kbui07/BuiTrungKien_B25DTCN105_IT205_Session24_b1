# Hệ thống quản lý hóa đơn Rikkei Coffee

class CoffeeOrder:
    # Thuế VAT mặc định
    vat_rate = 0.10

    def __init__(self, table_number):
        self.table_number = table_number
        self.__total_amount = 0

    # Thêm món vào hóa đơn
    def add_item(self, price):
        if price > 0:
            self.__total_amount += price

    # Đọc tổng tiền
    @property
    def total_amount(self):
        return self.__total_amount

    # Tính tiền sau VAT
    def calculate_final_bill(self):
        return self.__total_amount * (1 + CoffeeOrder.vat_rate)

    # Cập nhật VAT cho toàn hệ thống
    @classmethod
    def update_vat_rate(cls, new_rate):
        cls.vat_rate = new_rate


# Test chương trình

order_table1 = CoffeeOrder("Bàn 1")
order_table2 = CoffeeOrder("Bàn 2")

order_table1.add_item(50000)
order_table2.add_item(30000)

print("Tổng tiền Bàn 1:", order_table1.total_amount)
print("Tổng tiền Bàn 2:", order_table2.total_amount)

# Thử sửa trực tiếp tổng tiền
try:
    order_table1.total_amount = 0
except AttributeError:
    print("Không thể sửa trực tiếp total_amount!")

# Đổi VAT xuống 8%
CoffeeOrder.update_vat_rate(0.08)

print("VAT Bàn 1:", order_table1.vat_rate)
print("VAT Bàn 2:", order_table2.vat_rate)

print("Thanh toán Bàn 1:", order_table1.calculate_final_bill())
print("Thanh toán Bàn 2:", order_table2.calculate_final_bill())