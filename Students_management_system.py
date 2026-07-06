import json
import os

FILE_NAME = "students.json"


class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.grade = grade

    def to_dict(self):
        return {
            "id": self.student_id,
            "name": self.name,
            "grade": self.grade
        }


class StudentManager:
    def __init__(self):
        self.students = {}
        self.load_data()

    def load_data(self):
        if os.path.exists(FILE_NAME):
            with open(FILE_NAME, "r") as file:
                try:
                    data = json.load(file)
                    for student in data:
                        self.students[student["id"]] = Student(
                            student["id"],
                            student["name"],
                            student["grade"]
                        )
                except json.JSONDecodeError:
                    self.students = {}

    def save_data(self):
        data = [student.to_dict() for student in self.students.values()]
        with open(FILE_NAME, "w") as file:
            json.dump(data, file, indent=4)

    def add_student(self):
        student_id = input("Enter Student ID: ")

        if student_id in self.students:
            print("Student ID already exists!")
            return

        name = input("Enter Name: ")
        grade = input("Enter Grade: ")

        self.students[student_id] = Student(student_id, name, grade)
        self.save_data()
        print("Student added successfully.")

    def update_student(self):
        student_id = input("Enter Student ID to update: ")

        if student_id not in self.students:
            print("Student not found!")
            return

        name = input("Enter New Name: ")
        grade = input("Enter New Grade: ")

        self.students[student_id].name = name
        self.students[student_id].grade = grade

        self.save_data()
        print("Student updated successfully.")

    def delete_student(self):
        student_id = input("Enter Student ID to delete: ")

        if student_id in self.students:
            del self.students[student_id]
            self.save_data()
            print("Student deleted successfully.")
        else:
            print("Student not found!")

    def list_students(self):
        if not self.students:
            print("\nNo student records found.\n")
            return

        print("\n{:<10} {:<20} {:<10}".format("ID", "Name", "Grade"))
        print("-" * 42)

        for student in self.students.values():
            print("{:<10} {:<20} {:<10}".format(
                student.student_id,
                student.name,
                student.grade
            ))
        print()


def main():
    manager = StudentManager()
    manager.load_data()
    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. Update Student")
        print("3. Delete Student")
        print("4. List Students")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            manager.add_student()
        elif choice == "2":
            manager.update_student()
        elif choice == "3":
            manager.delete_student()
        elif choice == "4":
            manager.list_students()
        elif choice == "5":
            print("Thank you for using Student Management System!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()