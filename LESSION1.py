# Phân tích lỗi
# Vị trí lỗi:

# for employee_number in range(1, 4):
#     total_budget = 0   # reset về 0 mỗi vòng lặp
#     salary = int(input(...))
#     total_budget = total_budget + salary
# Hậu quả: Tổng quỹ lương không cộng dồn, chỉ bằng lương của nhân viên cuối cùng.
# Bài học: Biến tổng phải được khai báo trước vòng lặp, không được reset trong vòng lặp.

print("=== PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ===")
# Khai báo biến tổng trước vòng lặp
total_budget = 0
# Vòng lặp nhập lương cho 3 nhân viên
for employee_number in range(1, 4):
    print("Đang xử lý nhân viên số", employee_number)
    salary = int(input("Nhập mức lương (VND): "))
    total_budget = total_budget + salary   # cộng dồn
# In kết quả sau khi nhập xong
print("=> KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ:", total_budget, "VND")
