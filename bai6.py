# Nhập chuỗi số thập phân
number = input("Nhập một số thập phân: ")

# Chuyển sang float
number = float(number)

# Làm tròn và chuyển thành số nguyên
result = int(round(number))

# In kết quả
print("Số sau khi làm tròn và chuyển thành số nguyên:", result)