
student_name = "Prakash"
student_age = 21
student_marks = [85, 90, 95]



def addition(a, b):
    print("Addition:", a + b)


def display_details():
    print("Student Name:", student_name)
    print("Student Age:", student_age)



class Student:

    def show_marks(self):
        print("Student Marks:", student_marks)

    def calculate_total(self):
        print("Total Marks:", sum(student_marks))
