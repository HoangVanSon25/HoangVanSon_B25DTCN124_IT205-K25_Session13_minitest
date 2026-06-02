list = [
    
]

while True:
    choose = input("""
                    ========================================
                        QUẢN LÝ BÃI XE - SMART PARKING
                    ========================================
                        1. Thêm xe mới vào bãi
                        2. Hiển thị danh sách xe trong bãi
                        3. Tìm kiếm xe theo mã (id)
                        4. Xóa xe khỏi bãi (khi xe ra)
                        5. Thoát chương trình
                    ========================================
                        Nhập lựa chọn của bạn (1-5): """)
                   
    match choose:
        case "1":
            print("Bạn đã chọn Thêm xe mới vào bãi")
            type = input("Nhập loại xe (xe máy, ô tô, xe đạp): ").strip()
            owner = input("Nhập tên chủ xe: ").strip()
            if type == "" or owner == "":
                print("Thông tin không được để trống. Vui lòng nhập lại.")
                continue
            else:
                new_car = {
                    'id': len(list) + 1,
                    'type': type,
                    'owner': owner
                }
                list.append(new_car)
                print(f"Đã thêm xe mới với ID [{new_car['id']}] thành công!")
        case "2":
            print("Bạn đã chọn Hiển thị danh sách xe trong bãi")
            if list == []:
                print("Bãi xe hiện đang trống!")
            else:
                for car in list:
                    print(f"ID      |Loai xe           |Chủ xe")
                    print("---------------------------------")
                    print(f"{car['id']:<5}   |{car['type']:<15}   |{car['owner']}")
        case "3":
            print("Bạn đã chọn Tìm kiếm xe theo mã (id)")
            is_found = False
            id = input("Nhập mã (id) của xe cần tìm: ").strip()
            if id == "":
                print("Mã (id) không được để trống. Vui lòng nhập lại.")
                continue
            else:
                for car in list:
                    if str(car['id']) == id:
                        print(car)
                        is_found = True
                        break
                if not is_found:
                    print(f"Không tìm thấy xe có ID [{id}]. Vui lòng kiểm tra lại.")
        case "4":
            print("Bạn đã chọn Xóa xe khỏi bãi (khi xe ra)")
            is_found = False
            id = input("Nhập mã (id) của xe cần xóa: ").strip()
            if id == "":
                print("Mã (id) không được để trống. Vui lòng nhập lại.")
                continue
            else:
                for car in list:
                    if str(car['id']) == id:
                        list.remove(car)
                        print(f"Đã xóa xe ID [{id}] thành công!")
                        is_found = True
                        break
                if not is_found:
                    print(f"Không tìm thấy xe để xóa!")
        case "5":
            print("Bạn đã chọn Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ. Vui lòng nhập lại.")
        