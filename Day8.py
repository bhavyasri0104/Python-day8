print("=== day 8 : function===")

def show_student_tuple():
    student_id = ("bhavyasri", 25, "python batch", 2026)
    print("tuple data:", student_id)
    print(f"name: {student_id[0]}")

def show_student_dict():
    student = {"name": "bhavyasri", "age": 26, "course": "python"}
    print("dict data:", student)
    print(f"age: {student['age']}") # ikkada fix chesam

print("1. tuple version:")
show_student_tuple()

print("\n2. dictionary version:")
show_student_dict()

input("\nPress Enter to exit...")
