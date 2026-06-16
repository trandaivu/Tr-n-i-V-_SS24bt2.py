# Có thể bị gán dữ liệu sai như -50, "một trăm".
# Làm mất tính toàn vẹn dữ liệu.
# Các phép tính cộng/trừ điểm có thể cho kết quả sai hoặc gây lỗi chương trình.

# @points.setter
# Decorator này cho phép tạo "bộ lọc" trước khi cập nhật giá trị của thuộc tính.

# Không sử dụng bất kỳ thuộc tính hay dữ liệu nào của đối tượng (self).Do đó đây không phải hành vi của một đối tượng cụ thể mà là một hàm tiện ích chung.

class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        self.__points = 0
        self.points = points

    @property
    def points(self):
        return self.__points

    @points.setter
    def points(self, value):
        if isinstance(value, int) and value >= 0:
            self.__points = value
        else:
            print("Dữ liệu điểm không hợp lệ!")

    def add_points(self, amount):
        if isinstance(amount, int) and amount > 0:
            self.__points += amount
        else:
            print("Số điểm cộng không hợp lệ!")

    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000


card1 = MemberCard("Le Van C", 100)

print(f"Điểm ban đầu: {card1.points}")

card1.points = -50

print(f"Điểm sau khi gán sai: {card1.points}")

result = MemberCard.is_eligible_for_voucher(250000)

print(f"Khách hàng: {card1.customer_name}")
print(f"Điểm hiện tại: {card1.points}")
print(f"Hóa đơn 250k có được tặng Voucher không? {result}")