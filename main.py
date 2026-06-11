def display_list(vehicle_list):
    if not vehicle_list:
        print("Danh sách trống.")
        return
    print(f"{'ID':<10} {'Thông tin':<20} {'Định mức':<10} {'Km':<10} {'Nhiên liệu':<10}")
    for v in vehicle_list:
        print(f"{v['id']:<10} {v['info']:<20} {v['rate']:<10} {v['km']:<10} {v['fuel']:<10}")

def add_vehicle(vehicle_list):
    id_val = input("Nhập mã xe: ")
    info = input("Nhập biển số/tên tài xế: ")
    try:
        rate = float(input("Nhập định mức: "))
        vehicle_list.append({'id': id_val, 'info': info, 'rate': rate, 'km': 0, 'fuel': 0})
        print("Thêm thành công.")
    except ValueError:
        print("Dữ liệu không hợp lệ.")

def update_log(vehicle_list):
    id_val = input("Nhập mã xe cần cập nhật: ")
    for v in vehicle_list:
        if v['id'] == id_val:
            try:
                v['km'] = float(input("Nhập số km: "))
                v['fuel'] = float(input("Nhập nhiên liệu: "))
                print("Cập nhật thành công.")
                return
            except ValueError:
                print("Dữ liệu không hợp lệ.")
                return
    print("Không tìm thấy xe.")

def delete_vehicle(vehicle_list):
    id_val = input("Nhập mã xe cần xóa: ")
    for v in vehicle_list:
        if v['id'] == id_val:
            vehicle_list.remove(v)
            print("Đã xóa.")
            return
    print("Không tìm thấy.")

def search_vehicle(vehicle_list):
    key = input("Nhập ID hoặc biển số để tìm: ").lower()
    for v in vehicle_list:
        if key in v['id'].lower() or key in v['info'].lower():
            print(f"Tìm thấy: {v['id']} - {v['info']}")
            return
    print("Không tìm thấy.")

def show_statistics(vehicle_list):
    print("Chức năng thống kê.")

def classify_performance(vehicle_list):
    print("Chức năng phân loại.")

def main():
    vehicle_list = []
    while True:
        print("\n--- QUẢN LÝ ĐỘI XE ---")
        print("1. Danh sách | 2. Thêm | 3. Cập nhật | 4. Xóa | 5. Tìm kiếm | 6. Thống kê | 7. Phân loại | 8. Thoát")
        try:
            choice = int(input("Chọn: "))
            if choice == 1: display_list(vehicle_list)
            elif choice == 2: add_vehicle(vehicle_list)
            elif choice == 3: update_log(vehicle_list)
            elif choice == 4: delete_vehicle(vehicle_list)
            elif choice == 5: search_vehicle(vehicle_list)
            elif choice == 6: show_statistics(vehicle_list)
            elif choice == 7: classify_performance(vehicle_list)
            elif choice == 8: break
            else: print("Vui lòng chọn từ 1 đến 8.")
        except ValueError:
            print("Nhập sai định dạng, vui lòng nhập số.")
main()