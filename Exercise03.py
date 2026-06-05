students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]


def display_menu():
    print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====")
    print("1. Hiển thị danh sách học viên")
    print("2. Thêm học viên mới")
    print("3. Cập nhật điểm thi theo mã học viên")
    print("4. Đánh giá học lực của toàn bộ học viên")
    print("5. Thoát chương trình")


def display_students(student_list):
    if len(student_list) == 0:
        print("Danh sách học viên hiện đang trống.")
        return
    for i, student in enumerate(student_list, 1):
        print(
            f"{i}. Mã: {student['student_id']} | "
            f"Tên: {student['name']} | "
            f"Toán: {student['math_score']} | "
            f"Anh: {student['english_score']}"
        )


def add_student(student_list):
    while True:
        student_id = input("Nhập mã học viên: ").strip().upper()
        exists = False
        for student in student_list:
            if student["student_id"] == student_id:
                exists = True
                break
        if exists:
            print("Mã học viên đã tồn tại, vui lòng nhập mã khác!")
        elif student_id == "":
            print("Mã học viên không được để trống!")
        else:
            break

    while True:
        name = input("Nhập tên học viên: ").strip().title()
        if name == "":
            print("Tên học viên không được để trống!")
        else:
            break

    while True:
        math_score = input("Nhập điểm Toán: ").strip()
        check_score = math_score.replace(".", "", 1)
        if check_score.isdigit() and 0 <= float(math_score) <= 10:
            math_score = float(math_score)
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10")

    while True:
        english_score = input("Nhập điểm Anh: ").strip()
        check_score = english_score.replace(".", "", 1)
        if check_score.isdigit() and 0 <= float(english_score) <= 10:
            english_score = float(english_score)
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10")

    student_list.append(
        {
            "student_id": student_id,
            "name": name,
            "math_score": math_score,
            "english_score": english_score
        }
    )
    print("Thêm học viên thành công!")


def update_score(student_list):
    student_id = input("Nhập mã học viên cần cập nhật: ").strip().upper()
    found = False
    for student in student_list:
        if student["student_id"] == student_id:
            found = True
            while True:
                math_score = input("Nhập điểm Toán mới: ").strip()
                check_score = math_score.replace(".", "", 1)
                if check_score.isdigit() and 0 <= float(math_score) <= 10:
                    student["math_score"] = float(math_score)
                    break
                print("Điểm không hợp lệ, phải là số từ 0 đến 10")

            while True:
                english_score = input("Nhập điểm Anh mới: ").strip()
                check_score = english_score.replace(".", "", 1)
                if check_score.isdigit() and 0 <= float(english_score) <= 10:
                    student["english_score"] = float(english_score)
                    break
                print("Điểm không hợp lệ, phải là số từ 0 đến 10")
            print("Cập nhật điểm thành công!")
            break

    if not found:
        print(f"Không tìm thấy học viên mang mã {student_id}!")


def evaluate_students(student_list):
    if len(student_list) == 0:
        print("Danh sách học viên hiện đang trống.")
        return

    for student in student_list:
        average = (student["math_score"] + student["english_score"]) / 2
        if average >= 8:
            rank = "Giỏi"
        elif average >= 6.5:
            rank = "Khá"
        elif average >= 5:
            rank = "Trung bình"
        else:
            rank = "Yếu"
        print(
            f"Mã: {student['student_id']} | "
            f"Tên: {student['name']} | "
            f"ĐTB: {average:.2f} | "
            f"Xếp loại: {rank}"
        )


while True:
    display_menu()
    choice = input("Nhập lựa chọn: ").strip()
    match choice:
        case "1":
            display_students(students)

        case "2":
            add_student(students)

        case "3":
            update_score(students)

        case "4":
            evaluate_students(students)

        case "5":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")