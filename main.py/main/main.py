class DeliveryOrder:
    def __init__(self, id, customer_name, delivery_address, distance_km, cost_per_km
                 ,package_weight, extra_fee):
        self.id = id
        self.customer_name = customer_name
        self.delivery_address = delivery_address
        self.distance_km = distance_km
        self.cost_per_km = cost_per_km
        self.package_weight = package_weight
        self.extra_fee = extra_fee

        self.total_delivery_fee = self.calculate_delivery__fee
        self.delivery_type = self.classify_delyvery

    def calculate_delivery__fee(self):
        return self.distance_km * self.cost_per_km + self.extra_fee
    
    def classify_delyvery(self):
        if (self.total_delivery_fee >= 0 and self.total_delivery_fee < 50000):
            return "Gần"
        elif (self.total_delivery_fee >= 50000 and self.total_delivery_fee < 150000):
            return "Trung Bình"
        elif (self.total_delivery_fee >= 150000 and self.total_delivery_fee < 500000):
            return "Xa"
        elif (self.total_delivery_fee > 500000):
            return "Rất xa"
        else:
            raise ValueError("Vui lòng nhập số dương!!")
        
    
class DeliveryOrderManager:
    def __init__(self):
        self.order = []

    def add_order(self):
        while True:
            self.id = input("Nhập vào mã đơn hàng: ")
            if len(self.id) == 0:
                print("Mã đơn hàng không được để trống!")

            elif self.id in self.order:
                print("Mã đơn giao hàng không được trùng!")

            else:
                break

        while True:
            self.customer_name = input("Nhập vào Tên khách hàng: ")
            if len(self.customer_name) == 0:
                print("Tên khách hàng không được rỗng!")
            else:
                break

        while True:
            self.delivery_address = input("Nhập vào địa chỉ giao hàng: ")
            if len(self.delivery_address) == 0:
                print("Địa chỉ giao hàng không được rỗng!")
            else:
                break

        while True:
            self.distance_km = input("Nhập khoảng cách giao hàng: ")
            if len(self.distance_km) < 0:
                print("Khoảng cách giao hàng phải lớn hơn '0'")
            else:
                break

        while True:
            self.cost_per_km = input("Nhập đơn giá/km: ")
            if len(self.cost_per_km) <= 0:
                print("Đơn giá/km phải lớn hơn '0' hoặc bằng '0'")
            else:
                break
        
        while True:
            self.package_weight = input("Nhập khối lượng kiện hàng: ")
            if len(self.package_weight) < 0:
                print("Khối lượng kiện hàng phải lớn hơn '0'")
            else:
                break

        while True:
            self.extra_fee = input("Nhập phụ phí: ")
            if len(self.extra_fee) <= 0:
                print("Phụ phí lớn hơn '0' hoặc bằng '0'")
            else:
                break
        
        self.new_order = []
        self.new_order = DeliveryOrder(self.id, self.customer_name, self.delivery_address, self.distance_km, self.cost_per_km, self.package_weight, self.extra_fee)
        self.order = self.order.append(self.new_order)

        print("Thêm đơn hàng thành công")
    
    def show_all(self):
        print(f"{'Mã đơn giao hàng':<20} | "
              f"{'Tên khách hàng':<20} | "
              f"{'Địa chỉ giao hàng':<20} | "
              f"{'Khoảng cách giao hàng':<20} | "
              f"{'Đơn giá/km':<15} | "
              f"{'Khối lượng kiện hàng':<20} | "
              f"{'Phụ phí':<20} | "
              f"{'Tổng phí giao hàng':<20} | "
              f"{'Mã đơn giao hàng':<20} | "
              )
    
    def update_order():
        pass
    
    def delete_order():
        pass
    
    def search_order():
        pass
    
def check_list_dilyvery(list_dilyvery):
    if len(list_dilyvery) == 0:
        return False
    else:
        return True
    

list_dilyvery = []


while True:
    print("MENU".center(30,"="))
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn giao hàng mới")
    print("3. Cập nhật đơn giao hàng")
    print("4. Xoá đơn giao hàng")
    print("5. Tìm kiếm đơn giao hàng")
    print("6. Thoát")
    print("="*30)

    

    try:
        choice = int(input("Nhập lựa chọn của bạn: "))

    except ValueError:
        print("Vui lòng nhập số")

    else:
        match choice:
            case 1:
                if not (check_list_dilyvery(list_dilyvery)):
                    print("Danh sách đơn giao hàng hiện đang rỗng!")
                    continue
                print("Chức năng 1")
            
            case 2:
                print("Chức năng 2")
                new_order = DeliveryOrderManager
                print(new_order.add_order)

            case 3:
                if not (check_list_dilyvery(list_dilyvery)):
                    print("Danh sách đơn giao hàng hiện đang rỗng!")
                    continue
                print("Chức năng 3")

            case 4:
                if not (check_list_dilyvery(list_dilyvery)):
                    print("Danh sách đơn giao hàng hiện đang rỗng!")
                    continue
                print("Chức năng 4")

            case 5:
                if not (check_list_dilyvery(list_dilyvery)):
                    print("Danh sách đơn giao hàng hiện đang rỗng!")
                    continue
                print("Chức năng 5")

            case 6:
                print("Thoát chương trình!")
                break

            case _:
                print("Vui lòng lựa chọn chức năng (1-6)")
    


