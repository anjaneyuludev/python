class Student:
    student_dictionary = {}
    school_name='XYZ'

    def __init__(self):
        self.roll_no = input('\n\tEnter the Student Roll number:')
        self.name = input('\tEnter the Student Name:')
        self.phone_number = input('\tEnter the Student phone number:')
        self.address = input('\tEnter the student address:')
        self.student_class = input('\tEnter the student class[Ex:1 2 3 4 5 6 7 8]')

        if self.student_class in StudentClass.classes:
            StudentClass.classes[self.student_class].studentList.append(self)
        else:
            new_class = StudentClass(self.student_class)
            new_class.studentList.append(self)
            StudentClass.classes[self.student_class] = new_class
        self.student_class = StudentClass.classes[self.student_class]
        print('\nStudent Added Successfully')

    def getStudent(self):
        print('\n---Student Details---\n')
        print('\tRoll Number:', self.roll_no)
        print('\tName:', self.name)
        print('\tphone number:', self.phone_number)
        print('\taddress:', self.address)
        print('\tclass:', self.student_class)
        print('\tSchool Name: XYZ School')

    def updateStudent(self):
        print('\n\tselect option to update student details\n')
        print('\t\t\t1) to Change Student Name')
        print('\t\t\t2) to change Student phone number')
        print('\t\t\t3) to change  Student address') 
        print('\t\t\t4) to change Student class')
        option = input('\t\tEnter any above give option:')
        print()

        if option in ['1', '2', '3','4']:  
            if option == '1':
                self.name = input('\t\tEnter the student new name:')
                print('\n\t\tStudent Name Changed Successfully\n')
            elif option == '2':
               self.phone_number = input('\t\t\tEnter the student new phone number:')
               print('\n\t\tStudent phone number Changed Successfully\n')      
            elif option == '3':
                self.address =input('\t\t\tEnter the Student new Address:')
                print('\n\t\tStudent Address Changed Successfully\n')
            else:
                new_class = input('\t\t\tEnter the Student new class name:')
                self.student_class.studentList.remove(self)
                try:
                    self.student_class = StudentClass.classes[new_class]
                    self.student_class.studentList.aappend(self)
                except:
                    addClass =StudentClass(new_class) 
                    self.student_class = addClass
                    addClass.studentList.append(self)
                print('\n\t\tStudent class Changed Successfully\n')     

        else:
            print('\n\t\t you have choosen wrong option')
        @classmethod
        def updateSchoolName(cls,new_school_name):
            cls.school_name=new_school_name 
        @classmethod
        def gettotalStudents(cls):
            return len(cls.student_dictionary)
class StudentClass:
    classes= {}
    def __init__(self,name):
        self.name=name
        StudentClass.classes[name]=self
        self.studentList=[]            
def main():
    print(f'---Welcome to {Student.school_name} school---\n')
    print('t1) to get student details')
    print('t2) to add  new student')
    print('t3) to remove student')
    print('t4) to update student details')
    print('t5) to update school name')
    print('t6) to get number of students in school')
    print('t7) to get all students details')
    print('t8) to get all student details')
    option = input('enter Any Above give option:')
    print()
    if option == '1':
        roll_no = input('\tEnter the Roll Number of the student:')
        try:
            Student.student_dictionary[roll_no].getStudent()
        except:
            print('\t\t you have Entered the wrong roll number')       
    elif option == '2':
        new_student=Student()
        Student.student_dictionary[new_student.roll_no] =new_student
        
    elif option == '3':
        roll_no = input('\tEnter the roll number of the student:')
        try:
            Student.student_dictionary.pop(roll_no)
            Student.student_class.studentList.remove(Student)
            print('\t\t',"",'Student Deleted Succsessfully')
        except:
            print('\t\tNo Student there to delete')
    elif option == '4':
        roll_no = input('\tEnter the roll number of the student:')
        print()
        try:
            Student.student_dictionary[roll_no].updateStudent()
        except:
            print('\t\t\t you have enter the wrong  roll number')   
    elif option == '5':
        new_school_name = input('\tEnter the new school name:')
        Student.updateSchoolName(new_school_name)
        print('School name Changed Successfully')   
    elif option == '6':
        print(f'Total Number of Students in school: {Student.gettotalStudentscount()}')
    elif option == '7':
        if Student.student_dictionary:
            print(f'Total Number of Students in school: {Student.gettotalStudentscount()}')
            print('\nTotal Students List with Details\n')
            for sNO, student in enumerate (Student.student_dictionary.values()):
                print('Student-',sNO+1)
                student.getStudent()
                print()
        else:
            print('\t\tNo Students there')
    elif option == '8':
        try:
            student = StudentClass.classes[input('\tEnter the class name:')]
            print('\nStudents of class-', student.name)
            print(f'Total number of Students in Class {student.name}: {len(student.studentList)}')         
            print()
            for sNO, student in enumerate(student.studentList):
                print('Student-', sNO+1)
                student.getStudent()
                print()
        except:
            print('\n You entered wrong class name or no students there')
    if __name__ =='__main__':
       main()
       option = input('\nDo you want to Continue [y/n?]:')
       print()
