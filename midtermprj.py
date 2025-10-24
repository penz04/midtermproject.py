import random

class person:
    def __init__(self, name, age): 
        self.name = name
        self.age = age

    def displayInfo(self):
        print(f"name: {self.name}")
        print(f"age: {self.age}")


class student(person):
    def __init__(self, name, age, year, id, course):
        super().__init__(name, age)
        self.year = year
        self.id = id
        self.course = course

    def displayInfo(self):
        super().displayInfo()
        print(f"year level: {self.year}")
        print(f"id number: {self.id}")
        print(f"course: {self.course}")


class teacher(person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def displayInfo(self):
        super().displayInfo()
        print(f"subject taught: {self.subject}")


class teaching_assistance(student):
    def __init__(self, name, age, id):
        super().__init__(name, age, "N/A", id, "N/A")

    def displayInfo(self):
        super().displayInfo()
        print(f"assists in subject: (not set)")


class faculty(person):
    def __init__(self, name, age, department):
        super().__init__(name, age)
        self.department = department

    def displayInfo(self):
        super().displayInfo()
        print(f"department: {self.department}")


class graduatingStudent(student):
    def __init__(self, name, age, studentID, graduationYear):
        super().__init__(name, age, "N/A", studentID, "N/A")
        self.graduationYear = graduationYear

    def displayInfo(self):
        super().displayInfo()
        print(f"graduation year: {self.graduationYear}")


def options():
    menu = [
        "Students",
        "Teachers",
        "Teaching Assistants",
        "Faculty",
        "Graduating Students",
        "Exit"
    ]
    print("\n=== Main Menu ===")
    for i, item in enumerate(menu, start=1):
        print(f"{i}. {item}")
    print() 


def choice():
    actions = [
        "Add",
        "Remove",
        "View",
        "Return"
    ]
    print("\n--- Actions ---")
    for i, action in enumerate(actions, start=1):
        print(f"{i}. {action}")
    print()


def student_choice():

    name = input("Enter name: ")
    age = int(input("Enter age: "))

    while True:
        year = int(input("Enter your year level (1-3): "))
        if year <= 3:
            break
        else:
            print("Input a valid year level (1, 2, or 3 only).")

    student_id = input("Enter student ID: ")

    while True:
        course = input("Enter course: ")
        if course in avalable_courses:
            break
        else:
            print("we dont offer that course")

    return name, age, year, student_id, course


#for the students
def student_option():
    choice()
    picking = int(input("Enter a number: "))

    if picking == 1: 
        print("\n--- Add New Student ---")
        name, age, year, id, course = student_choice()
        enrollee = student(name, age, year, id, course)
        students.append(enrollee)
        print("Student added successfully!\n")
    elif picking == 2:
        if not students:
            print("\n No students to delete.\n")
            return

        print("\n--- Delete Student ---")
        student_id = input("Enter the Student ID to delete: ")

        for s in students:
            if s.id == student_id:
                students.remove(s)
                print(f"\n Student with ID {student_id} has been deleted.\n")
                return
            print(f"\n No student found with ID {student_id}.\n")

    elif picking == 3:
        print("\n--- Student List ---")
        if not students:
            print("No students enrolled yet.\n")
        else:
            for i, s in enumerate(students, start=1):
                print(f"\nStudent #{i}:")
                s.displayInfo()
            print()  
    elif picking == 4:
        print('hi')
    else:
        print("invalid input")

students = []
teachers = []
teachingassistance = []
facultys = []     # idea later facultys = {"Janitors":[],"IT_Supports":[],"Guidance_Counselors":[]}
graduatingStudents = []
avalable_courses = ["BSIT","BSSC","BSIS","BSLM"]

def schoolsystem():
    print("Welcome to DWCL enrollment \n")
    while True:
        options()
        access = int(input("Enter a number: "))
        if access == 1: 
            student_option()
        elif access == 2:
            choice()

        elif access == 3:
            choice()

        elif access == 4:
            choice()

        elif access == 5:
            choice()

        elif access == 6:
            print("Thank you for using our enrollment system")
            break

        else:
            print("Pick a valid number \n")
schoolsystem()

