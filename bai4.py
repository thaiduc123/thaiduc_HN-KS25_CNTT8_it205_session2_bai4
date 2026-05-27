# Giải pháp 1: Gộp điều kiện (Flat Logic)
# gộp tất cả điều kiện vào một 
# code ngắn, dễ, khó kiểm tra bug, dễ lỗi
# Giải pháp 2: Điều kiện lồng nhau (Nested If)
# kiểm tra từng điều kiện riêng biệt
# thông báo lỗi thực tế, dễ logic, code dài, phức tạp
# chọn 2

age = int(input("Nhập tuổi bệnh nhân: "))
blood_pressure = int(input("Nhập huyết áp tâm thu: "))
blood_sugar = int(input("Nhập đường huyết: "))
if age < 0 or blood_pressure < 0 or blood_sugar < 0:
    print("không hợp lệ")
else:
    if age >= 75:
        print("TỪ CHỐI PHẪU THUẬT")
    else:
        if blood_pressure < 90 or blood_pressure > 140:
            print("TỪ CHỐI PHẪU THUẬT")
        else:
            if blood_sugar >= 150:
                print("TỪ CHỐI PHẪU THUẬT")
            else:
                print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")