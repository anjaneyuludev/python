class Student:
    student_dictionary = {}
    school_name = 'XYZ'

    def __init__(self):
        self.roll_no = input('\n\tEnter the Student Roll number: ')
        self.name = input('\tEnter the Student Name: ')
        self.phone_number = input('\tEnter the Student phone number: ')
        self.address = input('\tEnter the student address: ')
        self.student_class = input('\tEnter the student class [Ex:1 2 3 4 5 6 7 8]: ')

        # Add student to class
        if self.student_class in StudentClass.classes:
            StudentClass.classes[self.student_class].studentList.append(self)
        else:
            new_class = StudentClass(self.student_class)
            new_class.studentList.append(self)
            StudentClass.classes[self.student_class] = new_class

        self.student_class = StudentClass.classes[self.student_class]
        print('\nStudent Added Successfully')

    def getStudent(self):
        print('\n--- Student Details ---\n')
        print('\tRoll Number:', self.roll_no)
        print('\tName:', self.name)
        print('\tPhone Number:', self.phone_number)
        print('\tAddress:', self.address)
        print('\tClass:', self.student_class.name)
        print(f'\tSchool Name: {Student.school_name}')

    def updateStudent(self):
        print('\n\tSelect option to update student details\n')
        print('\t\t1) Change Student Name')
        print('\t\t2) Change Student Phone Number')
        print('\t\t3) Change Student Address')
        print('\t\t4) Change Student Class')
        option = input('\tEnter any above option: ')
        print()

        if option == '1':
            self.name = input('\tEnter the new student name: ')
            print('\n\tStudent Name Changed Successfully\n')
        elif option == '2':
            self.phone_number = input('\tEnter the new student phone number: ')
            print('\n\tStudent Phone Number Changed Successfully\n')
        elif option == '3':
            self.address = input('\tEnter the new student address: ')
            print('\n\tStudent Address Changed Successfully\n')
        elif option == '4':
            new_class = input('\tEnter the new class name: ')
            self.student_class.studentList.remove(self)
            try:
                self.student_class = StudentClass.classes[new_class]
                self.student_class.studentList.append(self)
            except KeyError:
                addClass = StudentClass(new_class)
                self.student_class = addClass
                addClass.studentList.append(self)
            print('\n\tStudent Class Changed Successfully\n')
        else:
            print('\n\tYou have chosen a wrong option')

    @classmethod
    def updateSchoolName(cls, new_school_name):
        cls.school_name = new_school_name

    @classmethod
    def gettotalStudents(cls):
        return len(cls.student_dictionary)


class StudentClass:
    classes = {}

    def __init__(self, name):
        self.name = name
        StudentClass.classes[name] = self
        self.studentList = []


def main():
    while True:
        print(f'\n--- Welcome to {Student.school_name} School ---\n')
        print('1) Get student details')
        print('2) Add new student')
        print('3) Remove student')
        print('4) Update student details')
        print('5) Update school name')
        print('6) Get number of students in school')     
        print('7) Get all students details')
        print('8) Get students by class')
        print('9) Exit')

        option = input('Enter any option: ')
        print()

        if option == '1':
            roll_no = input('\tEnter the Roll Number of the student: ')
            try:
                Student.student_dictionary[roll_no].getStudent()
            except KeyError:
                print('\tYou entered the wrong roll number')
        elif option == '2':
            new_student = Student()
            Student.student_dictionary[new_student.roll_no] = new_student
        elif option == '3':
            roll_no = input('\tEnter the roll number of the student: ')
            try:
                student = Student.student_dictionary.pop(roll_no)
                student.student_class.studentList.remove(student)
                print('\tStudent Deleted Successfully')
            except KeyError:
                print('\tNo student found with that roll number')
        elif option == '4':
            roll_no = input('\tEnter the roll number of the student: ')
            try:
                Student.student_dictionary[roll_no].updateStudent()
            except KeyError:
                print('\tYou entered the wrong roll number')
        elif option == '5':
            new_school_name = input('\tEnter the new school name: ')
            Student.updateSchoolName(new_school_name)
            print('School Name Changed Successfully')
        elif option == '6':
            print(f'Total Number of Students in School: {Student.gettotalStudents()}')
        elif option == '7':
            if Student.student_dictionary:
                print(f'Total Number of Students in School: {Student.gettotalStudents()}')
                print('\nAll Students Details:\n')
                for sNO, student in enumerate(Student.student_dictionary.values(), start=1):
                    print(f'Student-{sNO}')
                    student.getStudent()
                    print()
            else:
                print('\tNo Students available')
        elif option == '8':
            class_name = input('\tEnter the class name: ')
            try:
                student_class = StudentClass.classes[class_name]
                print(f'\nStudents of Class {student_class.name}')
                print(f'Total number of Students: {len(student_class.studentList)}\n')
                for sNO, student in enumerate(student_class.studentList, start=1):
                    print(f'Student-{sNO}')
                    student.getStudent()
                    print()
            except KeyError:
                print('\nYou entered the wrong class name or no students there')
        elif option == '9':
            print('Exiting... Goodbye!')
            break
        else:
            print('Invalid option, please try again')


if __name__ == '__main__':
    main()
