# Name: Kasithat Panya
# Student ID: 6810545450

class Student:
    def __init__(self, student_id, name, major):
        self.student_id = student_id
        self._name = name
        self.__major = major
        self.credits = 0

    def get_info(self):
        return f"ID: {self.student_id}, Name: {self._name}\
, Major: {self.__major}, Credits: {self.credits}"
    
    def complete_course(self, course_credits):
        self.credits = self.credits + course_credits
    

id = input("Enter student ID: ")
name = input("Enter name: ")
major = input("Enter major: ")
student = Student(id, name, major)

print("---")

while True:
    credits = input("Enter credits (or 'done'): ")
    try: 
        int(credits)
    except:
        if credits.lower() == "done":
            break
    else:
        if int(credits) > 0:
            student.complete_course(int(credits))
print(Student.get_info(student))