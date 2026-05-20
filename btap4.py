'''Input
Hệ thống yêu cầu nhập 3 thông tin cho mỗi nhân viên:
Mã nhân viên:   NV001, DEV099
Họ và tên:	Nguyễn Văn A
Phòng ban:	IT, Marketing
Output
Nếu dữ liệu hợp lệ in ra “Phiếu Hồ sơ Nhân sự Điện tử”.
Nếu dữ liệu không hợp lệ hiển thị cảnh báo
Sau khi nhập đủ 3 người hiển thị thông báo hoàn tất chương trình.'''
'''Chương trình phải chạy đúng 3 lần.
Mỗi lần: Nhập dữ liệu nhân viên, kiểm tra dữ liệu hợp lệ, nếu hợp lệ -> in phiếu, nếu không hợp lệ -> cảnh báo và bỏ qua'''


TOTAL_EMPLOYEES = 3
def is_valid_input(data):
    return data.strip() != ""
print("HE THONG NHAP LIEU NHAN SU TECHCORP\n")
for employee_number in range(1, TOTAL_EMPLOYEES + 1):
    print(f"NHAP THONG TIN NHAN VIEN THU {employee_number}")
    employee_id = input("Nhap ma nhan vien: ")
    full_name = input("Nhap ho va ten: ")
    department = input("Nhap phong ban: ")
    if not is_valid_input(employee_id) or not is_valid_input(full_name):
        print("\n[CẢNH BÁO] Dữ liệu tên hoặc mã không hợp lệ!")
        print("Hủy bỏ tạo hồ sơ cho nhân viên này.\n")
    else:
        print("\nPHIEU HO SO NHAN SU")
        print(f"Ma nhan vien : {employee_id.strip()}")
        print(f"Ho va ten    : {full_name.strip()}")
        print(f"Phong ban    : {department.strip()}")
print("Da hoan tat onboarding cho 3 nhan vien.")
print("Chuong trinh ket thuc.")