def register_student(name, roll_number):
    if not name or not roll_number:
        print("Name and roll number are required.")
        return

    print("Student Registration")
    print("Name:", name)
    print("Roll Number:", roll_number)


register_student("Ali", "CS-101")
