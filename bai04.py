class_count = int(input("Nhập số lớp: "))
for classroom in range(1, class_count + 1):
    print(f" Lớp {classroom} ")
    #  case 1: nhập âm -> bắt nhập lại
    while True:
        student_count = int(input("Nhập số học viên đi học: "))
        if student_count < 0:
            print("Số học viên không hợp lệ. Vui lòng nhập lại.")
        else:
            break
    # case 2: lớp vắng
    if student_count == 0:
        print("Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.")
        continue
    # Xử lý hợp lệ
    print(f"Lớp {classroom} có {student_count} học viên.")