# Student Management System using Python OOP

class Student:
    school_name = "ABC School"   # class variable

    def __init__(self, roll_no, name, marks):
        self.roll_no = roll_no
        self.name = name
        self.__marks = marks   # private variable (encapsulation)

    def update_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
            print("Marks updated successfully")
        else:
            print("Invalid marks")

    def get_marks(self):
        return self.__marks

    def calculate_grade(self):
        if self.__marks >= 90:
            return "A"
        elif self.__marks >= 75:
            return "B"
        elif self.__marks >= 60:
            return "C"
        else:
            return "D"

    def display(self):
        print(
            f"Roll No: {self.roll_no}, "
            f"Name: {self.name}, "
            f"Marks: {self.__marks}, "
            f"Grade: {self.calculate_grade()}"
        )


class StudentManagement:
    def __init__(self):
        self.students = []   # encapsulation

    def add_student(self, student):
        self.students.append(student)
        print("Student added successfully")

    def show_students(self):
        if not self.students:
            print("No students found")
            return
        print("\n--- Student List ---")
        for s in self.students:
            s.display()

    def find_student(self, roll_no):
        for s in self.students:
            if s.roll_no == roll_no:
                return s
        return None


# Menu-driven program
system = StudentManagement()

while True:
    print("\n--- Student Management Menu ---")
    print("1. Add Student")
    print("2. Show Students")
    print("3. Update Marks")
    print("4. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        roll = int(input("Enter Roll No: "))
        name = input("Enter Name: ")
        marks = int(input("Enter Marks: "))
        student = Student(roll, name, marks)
        system.add_student(student)

    elif choice == 2:
        system.show_students()

    elif choice == 3:
        roll = int(input("Enter Roll No: "))
        student = system.find_student(roll)
        if student:
            marks = int(input("Enter New Marks: "))
            student.update_marks(marks)
        else:
            print("Student not found")

    elif choice == 4:
        print("Exiting Student Management System")
        break

    else:
        print("Invalid choice")
