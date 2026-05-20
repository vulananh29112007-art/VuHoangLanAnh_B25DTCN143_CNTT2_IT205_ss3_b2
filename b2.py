print ("- HỆ THỐNG GỬI EMAIL THƯỜNG TẾT -- ")

# Vòng Lặp chạy đúng 3 Lần cho 3 nhân viên
for employee_number in range(1, 4):
    print ("- Đang xử lý nhân viên số", employee_number, " --- ")

    # Yêu cầu kế toán nhập dữ Liệu
    working_days = int (input ("Nhập số ngày công trong tháng: "))

    # Kiểm tra diều kiện
    if working_days == 0:
        print ("CẢNH BÁO: Nhân viên nghỉ cả tháng. Không xét duyệt thưởng.")
        print("------------------------------------------ \n")
    else:
        bonus_amount = working_days * 200000
        print ("-> Đã gửi Email: Chúc mừng nhận dược", bonus_amount, "VNĐ tiền thưởng!")
        print("------------------------------------------ \n")

print ("Đã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")

# việc được gửi cả mail chúc mừng trong khi nhân viên đó cả tháng không đi làm bởi vì người code cho print ngay bên dưới cuối của vòng lặp for
# nhưng lại không chia trường nào cần in ra được thưởng, trường hợp nào cần cảnh báo
# sửa: chia trường hợp được thưởng và cảnh báo bằng if else sau đó chia print vào trường hợp hợp lí
