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
        print(f"subject: {self.subject}")


class teaching_assistance(person):
    def __init__(self, name, age, year, id, course, subject):
        super().__init__(name, age)
        self.year = year
        self.id = id
        self.course = course
        self.subject = subject

    def displayInfo(self):
        super().displayInfo()
        print(f"year level: {self.year}")
        print(f"id number: {self.id}")
        print(f"course: {self.course}")
        print(f"assists in subject: {self.subject}")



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
        course = input("Enter course: ").upper()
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
                confirmation = input("are you sure you want to remove this student?")
                if confirmation == "yes":
                    students.remove(s)
                    print(f"\n Student with ID {student_id} has been deleted.\n")
                elif confirmation == "no":
                    print("thank you for saving this child \n")
                    return
                else:
                    print("Input yes/no")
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
        return
    else:
        print("invalid input")


#for the teacher
def teacher_choice():

    name = input("Enter name: ")
    age = int(input("Enter age: "))
    while True:
        print(f"Avalable subjects: {avalable_subject}")
        subject = input("Enter Subject: ").upper()
        if subject in avalable_subject:
            break
        else:
            print("we dont offer that subject")
    return name, age, subject


#for the teacher
def teacher_option():
    choice()
    picking = int(input("Enter a number: "))

    if picking == 1: 
        print("\n--- Add New Teacher ---")
        name, age,subject = teacher_choice()
        teaching_staff = teacher(name, age, subject)
        teachers.append(teaching_staff)
        print("teacher added successfully!\n")

    elif picking == 2:
        if not teachers:
            print("\n No teacher to delete.\n")
            return

        print("\n--- Delete teacher ---")
        del_teacher = input("Enter the teacher ID to delete: ")

        for t in teachers:
            if t.name == del_teacher:
                teachers.remove(t)
                print(f"\n teacher Named {del_teacher} has been deleted.\n")
                return
            print(f"\n No teacher found with ID {del_teacher}.\n")

    elif picking == 3:
        print("\n--- teacher List ---")
        if not teachers:
            print("No teacher applied yet.\n")
        else:
            for i, s in enumerate(teachers, start=1):
                print(f"\teacher #{i}:")
                s.displayInfo()
            print()  
    elif picking == 4:
        return
    else:
        print("invalid input")

#teaching assistance
def teaching_assistance_choice():

    name = input("Enter name: ")
    age = int(input("Enter age: "))
    while True:
        year = int(input("Enter your year level (3 or 4): "))
        if year == 3 or year == 4:
            break
        else:
            print("you are not ellegable to be a student assistant.")
    student_id = input("Enter student ID: ")        

    while True:
        print(f"Avalable subjects: {avalable_subject}")
        subject = input("Enter Subject: ").upper()
        if subject in avalable_subject:
            break
        else:
            print("we dont offer that subject")

    while True:
        print("\nAvailable Science & Technology Courses:")
        for code, course in STcourse.items():
            print(f"{code} - {course}")
        
        course_code = input("Enter course code (e.g., SCI_ED): ").upper()
        if course_code in STcourse:
            course_name = STcourse[course_code]
            break
        else:
            print("Invalid course code. Please try again.")
        
    return name, age, year, student_id, course_code, course_name


#for the teaching assistance
def teaching_assistance_option():
    choice()
    picking = int(input("Enter a number: "))

    if picking == 1: 
        print("\n--- Regester new OJT Student ---")
        name, age, year, student_id, course_code, course_name = teaching_assistance_choice()
        teaching_assistance_students = teaching_assistance(name, age, year, student_id, course_code, course_name)
        teachingassistance.append(teaching_assistance_students)
        print("teacher added successfully!\n")

    elif picking == 2:
        if not teachingassistance:
            print("\n No teacher to delete.\n")
            return

        print("\n--- Delete teacher ---")
        del_teacher_assistant = input("Enter the teacher ID to delete: ")

        for t in teachingassistance:
            if t.id == del_teacher_assistant:
                teachingassistance.remove(t)
                print(f"\n Student teacher Named {del_teacher_assistant} has been deleted.\n")
                return
            print(f"\n No Student teacher found with ID {del_teacher_assistant}.\n")

    elif picking == 3:
        print("\n--- Student teacher List ---")
        if not teachingassistance:
            print("No Student teacher is yet to inroll.\n")
        else:
            for i, s in enumerate(teachingassistance, start=1):
                print(f"Student teacher #{i}:")
                s.displayInfo()
            print()  
    elif picking == 4:
        return
    else:
        print("invalid input")

#faculty
def faculty_choice():

    name = input("Enter name: ")
    age = int(input("Enter age: "))
    while True:
        print(f"Avalable faculty position: {faculty_lists}")
        department = input("Enter a faculty position: ").upper()
        if department in faculty_lists:
            break
        else:
            print("we dont offer position")
    return name, age, department


#faculty
def faculty_option():
    choice()
    picking = int(input("Enter a number: "))

    if picking == 1: 
        print("\n--- Add New Teacher ---")
        name, age,department = faculty_choice()
        facultys_staff = faculty(name, age, department)
        facultys.append(facultys_staff)
        print("teacher added successfully!\n")

    elif picking == 2:
        if not facultys:
            print("\n No facultys to delete.\n")
            return

        print("\n--- Delete facultys ---")
        del_faculty = input("Enter the facultys name to delete: ")

        for t in facultys:
            if t.name == del_faculty:
                facultys.remove(t)
                print(f"\n facultys Named {del_faculty} has been deleted.\n")
                return
            print(f"\n No facultys found with ID {del_faculty}.\n")

    elif picking == 3:
        print("\n--- facultys List ---")
        if not facultys:
            print("No facultys applied yet.\n")
        else:
            for i, s in enumerate(facultys, start=1):
                print(f"\n facultys #{i}:")
                s.displayInfo()
            print()  
    elif picking == 4:
        return
    else:
        print("invalid input")

#container
students = []
teachers = []
teachingassistance = []
facultys = []     # idea later facultys = {"Janitors":[],"IT_Supports":[],"Guidance_Counselors":[]}
graduatingStudents = []



avalable_courses = ["GAS","ABM","STEM","HUMSS","ICT"]
avalable_subject = ["ART APP","DISCRITE MATH","UTS","RIZAL","HISTORY"]
STcourse = {
    "SCI_ED": "Science Education",
    "TLE_ED": "Technology and Livelihood Education",
    "ICT_ED": "Information and Communication Technology Education",
    "MATH_ED": "Mathematics Education",
    "PHYSCI_ED": "Physical Science Education"
}
faculty_lists = ["JANITORS", "IT", "COUNSILOR", "COOK", "GUARD"]


def schoolsystem():
    print("Welcome to DWCL enrollment \n")
    while True:
        options()
        access = int(input("Enter a number: "))
        if access == 1: 
            student_option()

        elif access == 2:
            teacher_option()

        elif access == 3:
            teaching_assistance_option()

        elif access == 4:
            faculty_option()

        elif access == 5:
            choice()

        elif access == 6:
            print("Thank you for using our enrollment system")
            break

        else:
            print("Pick a valid number \n")

schoolsystem()

