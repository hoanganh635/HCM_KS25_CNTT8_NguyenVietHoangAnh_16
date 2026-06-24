class DeliveryOrder:
    def __init__(self,id,customer_name,delivery_address,distance_km,cost_per_km,package_weight,extra_fee):
        self.id = id
        self.customer_name = customer_name
        self.delivery_address = delivery_address
        self.distance_km = distance_km
        self.cost_per_km = cost_per_km
        self.package_weight = package_weight
        self.extra_fee = extra_fee
        
        self.total_delivery_fee = 0
        self.delivery_type = ""
        
    def colculate_delivery_fee(self):
        self.total_delivery_fee = (self.distance_km * self.cost_per_km) + self.extra_fee
        
    def classify_delivery(self):
        if(self.total_delivery_fee >= 500000):
            self.delivery_type = "Rất xa"
        elif(self.total_delivery_fee >= 150000):
            self.delivery_type = "Xa"
        elif(self.total_delivery_fee >= 50000):
            self.delivery_type = "Trung bình"
        else:
            self.delivery_type = "Gần" 

    def update_infor(self,distance,cost,weigt,fee):
        self.distance_km = distance
        self.cost_per_km = cost
        self.package_weight = weigt
        self.extra_fee = fee

class DeliveryOrderManager:
    def __init__(self):
        self.orders = []
        
    def add_order(self,new_order):
        self.orders.append(new_order)
        
    def find_index(self,id_input):
        for item in self.orders:
            if(item.id = id_input):
                return id
        return None
        
    def show_all(self):
        if(len(self.orders) == 0):
            print("Danh sách trống !")
        else:
            print("DANH SACH ")
            print(f"| {'ID':<10} |"
                  f"| {'Tên KH':<10} |"
                  f"| {'Dia chi':<10} |"
                  f"| {'khoang canh':<10} |"
                  f"| {'don gia':<10} |"
                  f"| {'khoi luong':<10} |"
                  f"| {'phụ phí':<10} |"
                  f"| {'tổng phí':<10} |"
                  f"| {'Loại':<10} |")
            print("-"*30)
            for item in self.orders:
                print(f"| {item.id:<10} |"
                  f"| {item.customer_name:<10} |"
                  f"| {item.delivery_address:<10} |"
                  f"| {item.distance_km:<10} |"
                  f"| {item.cost_per_km:<10} |"
                  f"| {item.package_weight:<10} |"
                  f"| {item.extra_fee:<10} |"
                  f"| {item.total_delivery_fee:<10} |"
                  f"| {item.delivery_type:<10} |")
            print("-"*30)
                   
    def check_id_if_duplicate(self,new_id):
        for item in self.orders:
            if(item.id == new_id):
                raise ValueError("Lỗi : Trùng ID")
        return new_id

def invalid_choice(start,end):
    while True:
        try:
            choice = int(input("Nhập lực chọn (1-->6)"))
            if(choice < start or choice > end):
                print("Nhập (1-->6)")
                continue
            return choice
        except ValueError:
            print("ko hợp lệ, phải nhập số ")
    
def check_input_if_none(string):
    while True:
        input_data = input(f"{string} : ").strip()
        if(len(input_data) == 0):
            print(" ko dc bỏ trống !")
            continue
        return input_data
    
def check_input_lt_0(data):
    while True:
        if data.isdecimal():
           if data > 0:
               return data
        else:
            print("phai lon hon 0")
            continue 
    
choice = 0
order_list = DeliveryOrderManager()
while choice != 6:
    print("""
            =====================MENU=========================
            1. Hiển thị danh sách giao hàng
            2. Thêm đơn hàng mới
            3. Cập nhật đơn giao hàng
            4. Xóa đơn giao hàng
            5. Tìm kiếm đơn giao hàng
            6. Thoát
            """)
    choice = invalid_choice(1,6)
    
    match choice:
        case 1:
            print("1. Hiển thị danh sách giao hàng")
            order_list.show_all()
            
        case 2:
            print("2. Thêm đơn hàng mới")
            input_new_id = check_input_if_none("Mời nhập ID")
            try:
                check = order_list.check_id_if_duplicate(input_new_id)
            except Exception as e:
                print(e)
                continue
            
            input_new_name = check_input_if_none("Mời nhập Tên")
            input_new_address = check_input_if_none("Mời nhập Địa chỉ")
         
            input_new_distance = check_input_if_none("Mời nhập Khoảng cách")
            check_distance = check_input_lt_0(input_new_distance)
            input_new_cost = check_input_if_none("Mời nhập đơn giá")
            check_cost = check_input_lt_0(input_new_cost)
            input_new_weight = check_input_if_none("Mời nhập Khoi luong")
            check_weight = check_input_lt_0(input_new_weight)
            input_new_fee = check_input_if_none("Mời nhập phụ phí")
            check_fee = check_input_lt_0(input_new_fee)
            
            new_order = DeliveryOrder(input_new_id,input_new_name,input_new_address,input_new_distance,input_new_cost,input_new_weight,input_new_fee)
            new_order.colculate_delivery_fee()
            new_order.classify_delivery()
            order_list.add_order(new_order)
            print("thêm thanh công !")
            
        
        case 3:
            print("3. Cập nhật đơn giao hàng")
            input_id = check_input_if_none("moi nhap ID")
            check =  order_list.check_id_if_duplicate(input_id)
            
            try:
                check = order_list.check_id_if_duplicate(input_id)
            except Exception as e:
                print(e)
                continue
            
            
            
        case 4:
            
        case 5:
            
        case 6:
            print("thoát chương trình !")
                
        