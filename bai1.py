# Phân tích lỗi
# Code đang duyệt tháng trước, rồi mới đến chi nhánh nên dữ liệu bị nhóm theo tháng
# Yêu cầu đúng là phải nhóm theo chi nhánh
# Vòng lặp ngoài: chi nhánh
# Vòng lặp trong: tháng

branch_count = int(input("Nhập số lượng chi nhánh: "))
mouth_count = 3
result = ""
for branch in range(1,branch_count+1):
    for mouth in range(1,mouth_count+1):
        revenue = int(input(f"Nhập doanh thu Chi nhánh {branch}, tháng {mouth}: "))
        result += f"Chi nhánh {branch}, tháng {mouth}: {revenue} triệu đông\n"
print(result)

