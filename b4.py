id_patient = input("Nhập Mã bệnh nhân : ")

temperature = float(input("Nhập Nhiệt độ cơ thể : "))
heart_rate = int(input("Nhập Nhịp tim : "))

print("\n--- KẾT QUẢ CHUẨN HÓA DỮ LIỆU ---")
print("Mã bệnh nhân:", id_patient)

print(f"Nhiệt độ cơ thể: {temperature} độ C")
print("=> Kiểu dữ liệu hệ thống ghi nhận:", type(temperature))

print(f"Nhịp tim: {heart_rate} nhịp/phút")
print("=> Kiểu dữ liệu hệ thống ghi nhận:", type(heart_rate))

print("------------------------------------------\n")
print("Thông báo: Dữ liệu hợp lệ. Màn hình Monitor đã sẵn sàng kết nối!")