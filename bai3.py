# code ban đầu

# print(" - HỆ THỐNG GỬI EMAIL THƯỞNG TẾT -")
# # Vòng lập chạy dùng 3 lần cho 3 nhân viên
# for employee number in za(1, 4):
# print(" Đang xử lý nhân viên số", employee number,
# # Yêu cầu kế toàn nhập dữ liệu
# working days = int(input("Nhập số ngày công trong tháng: "))
# # Kiểm tra điều kiện
# if working days = 0:
# 11:30 ("CẢNH BÁO: Nhân viên nghi cả tháng. Không xét duyệt thường.")
# bonus_amount working days * 200000
# print(" Đã gửi Email: Chúc mừng nhận dược", bonus amount, "VNĐ tiên thường!")
# print("-
# -\n")
# (Đã hoàn tất quá trình duyệt thường cho 3 nhân viên!")

'''
Phân tích lỗi

Hệ thống in cảnh báo:
"nhân viên nghỉ cả tháng. hông xét duyệt thưởng."

nhưng chương trình vẫn tiếp tục chạy xuống dưới.

bonus_amount = working_days * 200000
= 0 * 200000
= 0

sau đó hệ thống vẫn gửi email thưởng.

nguyên nhân:
khối tính thưởng và gửi email, nằm ngoài cấu trúc điều kiện.
chương trình không có lệnh điều hướng để bỏ qua nhân viên hiện tại.
bởi vậy dù đã vào nhánh cảnh báo, vòng lặp vẫn tiếp tục thực thi phần code phía dưới.
'''

# Sửa lỗi

print("- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT -")

for employee_number in range(1, 4):

    print("Đang xử lý nhân viên số", employee_number)

    working_days = int(input("Nhập số ngày công trong tháng: "))

    if working_days == 0:
        print("CẢNH BÁO: Nhân viên nghỉ cả tháng. Không xét duyệt thưởng.")
        continue

    bonus_amount = working_days * 200000

    print("Đã gửi Email: Chúc mừng nhận được",
          bonus_amount, "VNĐ tiền thưởng!")

print("\nĐã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")