import json
import os
import csv

from colorama import Fore
from student import Student


class StudentManager:

    def __init__(self):
        self.file_path = "data/students.json"
        self.students = self.load_students()

    # LOAD STUDENTS 
    def load_students(self):
        if not os.path.exists(self.file_path):
            return []

        with open(self.file_path, "r") as file:
            try:
                return json.load(file)
            except json.JSONDecodeError:
                return []

    # SAVE STUDENTS 
    def save_students(self):
        with open(self.file_path, "w") as file:
            json.dump(self.students, file, indent=4)

    # GENERATE ID
    def generate_id(self):
        if not self.students:
            return 1
        return max(student["student_id"] for student in self.students) + 1

    # ADD STUDENT 
    def add_student(self, name, age, course, city, phone, email):

        student = Student(
            self.generate_id(),
            name,
            age,
            course,
            city,
            phone,
            email
        )

        self.students.append(student.to_dict())
        self.save_students()

        # print("\n✅ Student Added Successfully.")
        print(Fore.GREEN + "✅ Student Added Successfully.")

    # VIEW STUDENTS
    def view_students(self):

        if not self.students:
            print("\nNo Students Found.")
            return

        print("\n========== STUDENT LIST ==========\n")

        for student in self.students:
            print(f"ID      : {student['student_id']}")
            print(f"Name    : {student['name']}")
            print(f"Age     : {student['age']}")
            print(f"Course  : {student['course']}")
            print(f"City    : {student['city']}")
            print(f"Phone   : {student['phone']}")
            print(f"Email   : {student['email']}")
            print("-" * 40)

                # SEARCH STUDENT
    def search_student(self, student_id):

        for student in self.students:
            if student["student_id"] == student_id:
                print("\n===== Student Found =====")
                print(f"ID      : {student['student_id']}")
                print(f"Name    : {student['name']}")
                print(f"Age     : {student['age']}")
                print(f"Course  : {student['course']}")
                print(f"City    : {student['city']}")
                print(f"Phone   : {student['phone']}")
                print(f"Email   : {student['email']}")
                return

        print("\n❌ Student Not Found!")

    #  UPDATE STUDENT
    def update_student(self, student_id):

        for student in self.students:

            if student["student_id"] == student_id:

                print("\nLeave blank if you don't want to change the value.\n")

                name = input(f"Name ({student['name']}): ")
                age = input(f"Age ({student['age']}): ")
                course = input(f"Course ({student['course']}): ")
                city = input(f"City ({student['city']}): ")
                phone = input(f"Phone ({student['phone']}): ")
                email = input(f"Email ({student['email']}): ")

                if name:
                    student["name"] = name
                if age:
                    student["age"] = age
                if course:
                    student["course"] = course
                if city:
                    student["city"] = city
                if phone:
                    student["phone"] = phone
                if email:
                    student["email"] = email

                self.save_students()

                # print("\n✅ Student Updated Successfully.")
                print(Fore.GREEN + "✅ Student Updated Successfully.")
                return

        print("\n❌ Student Not Found.")

    # DELETE STUDENT 
    def delete_student(self, student_id):

        for student in self.students:

            if student["student_id"] == student_id:

                self.students.remove(student)
                self.save_students()

                # print("\n✅ Student Deleted Successfully.")
                print(Fore.GREEN + "✅ Student Deleted Successfully.")
                return

        print("\n❌ Student Not Found.")

    #  EXPORT CSV 
    def export_csv(self):

        csv_file = "data/students.csv"

        with open(csv_file, "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                "Student ID",
                "Name",
                "Age",
                "Course",
                "City",
                "Phone",
                "Email"
            ])

            for student in self.students:

                writer.writerow([
                    student["student_id"],
                    student["name"],
                    student["age"],
                    student["course"],
                    student["city"],
                    student["phone"],
                    student["email"]
                ])

        # print("\n✅ CSV Exported Successfully.")
        print(Fore.GREEN + "✅ CSV Exported Successfully.")