parking_lot = []
next_id = 1

while True:
    print("\n" + "="*10 + " SMART PARKING SYSTEM " + "="*10)
    print("1. Check-in (Nhập bãi)")
    print("2. Báo cáo tồn kho (Danh sách xe)")
    print("3. Tìm kiếm xe")
    print("4. Check-out (Xuất bãi & Tính phí)")
    print("5. Thoát")
    print("="*42)
    
    choice = input("Chọn chức năng (1-5): ").strip()
    
    if choice == "1":
        plate = input("Nhập biển số xe: ").strip()
        while not plate:
            print("[Lỗi]: Biển số xe không được để trống!")
            plate = input("Nhập lại biển số xe: ").strip()
            
        is_duplicate = False
        for vehicle in parking_lot:
            if vehicle["plate"] == plate:
                is_duplicate = True
                break
                
        if is_duplicate:
            print(f"[Lỗi]: Biển số {plate} đã tồn tại trong bãi!")
            continue
            
        while True:
            print("Chọn loại xe:")
            print("1. Xe máy")
            print("2. Ô tô")
            type_choice = input("Nhập lựa chọn (1 hoặc 2): ").strip()
            if type_choice == "1":
                vehicle_type = "Xe máy"
                break
            elif type_choice == "2":
                vehicle_type = "Ô tô"
                break
            else:
                print("[Lỗi]: Loại xe không hợp lệ! Vui lòng chọn lại.")
                
        while True:
            try:
                entry_time = int(input("Nhập giờ vào (0-24): "))
                if 0 <= entry_time <= 24:
                    break
                else:
                    print("[Lỗi]: Giờ vào phải nằm trong khoảng từ 0 đến 24!")
            except ValueError:
                print("[Lỗi]: Giờ vào phải là một số nguyên!")
                
        new_vehicle = {
            "id": next_id,
            "plate": plate,
            "type": vehicle_type,
            "entry_time": entry_time
        }
        parking_lot.append(new_vehicle)
        next_id += 1
        print(f"[Thành công]: Xe {plate} đã vào bãi với ID: {new_vehicle['id']}")
        
    elif choice == "2":
        if not parking_lot:
            print("[ERR-01]: Bãi xe hiện tại trống!")
        else:
            print("\n" + "-"*55)
            print(f"{'ID':<5} | {'Biển số':<15} | {'Loại xe':<12} | {'Giờ vào':<8}")
            print("-"*55)
            for vehicle in parking_lot:
                print(f"{vehicle['id']:<5} | {vehicle['plate']:<15} | {vehicle['type']:<12} | {vehicle['entry_time']:<8}")
            print("-"*55)
            
    elif choice == "3":
        search_plate = input("Nhập biển số xe cần tìm: ").strip()
        while not search_plate:
            print("[Lỗi]: Biển số không được để trống!")
            search_plate = input("Nhập biển số xe cần tìm: ").strip()
            
        found_vehicle = None
        for vehicle in parking_lot:
            if vehicle["plate"] == search_plate:
                found_vehicle = vehicle
                break
                
        if found_vehicle:
            print("\n[Kết quả tìm thấy]:")
            print(found_vehicle)
        else:
            print(f"[ERR-04]: Không tìm thấy biển số {search_plate} trong hệ thống!")
            
    elif choice == "4":
        checkout_plate = input("Nhập biển số xe cần ra: ").strip()
        while not checkout_plate:
            print("[Lỗi]: Biển số không được để trống!")
            checkout_plate = input("Nhập biển số xe cần ra: ").strip()
            
        target_vehicle = None
        target_index = -1
        for i in range(len(parking_lot)):
            if parking_lot[i]["plate"] == checkout_plate:
                target_vehicle = parking_lot[i]
                target_index = i
                break
                
        if not target_vehicle:
            print(f"[Lỗi]: Không tìm thấy biển số {checkout_plate} trong hệ thống!")
            continue
            
        while True:
            try:
                exit_time = int(input("Nhập giờ ra (0-23): "))
                if not (0 <= exit_time <= 23):
                    print("[Lỗi]: Giờ ra phải nằm trong khoảng từ 0 đến 23!")
                    continue
                    
                if exit_time < target_vehicle["entry_time"]:
                    print("[Lỗi]: Giờ ra phải sau hoặc bằng giờ vào!")
                    continue
                    
                break
            except ValueError:
                print("[Lỗi]: Giờ ra phải là một số nguyên!")
                
        duration = exit_time - target_vehicle["entry_time"]
        if duration == 0:
            duration = 1
            
        if target_vehicle["type"] == "Xe máy":
            fee = duration * 5000
        else:
            fee = duration * 15000
            
        print(f"Tổng phí phải trả: {fee} VNĐ")
        parking_lot.pop(target_index)
        print(f"[Thành công]: Đã xóa xe ID {target_vehicle['id']} thành công!")
        
    elif choice == "5":
        print("Cảm ơn bạn đã sử dụng hệ thống!")
        break
        
    else:
        print("[Lỗi]: Lựa chọn không hợp lệ! Vui lòng nhập từ 1 đến 5.")