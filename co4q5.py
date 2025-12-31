'''Create a Python program to demonstrate inheritance.
Define a parent class Student that stores the name of a student and displays it using a method.
Define a child class MCAStudent that inherits from Student and adds an additional data member for the semester.
Use the super() function to call the parent class constructor.
Display the student’s name and semester using appropriate methods. Accept the values through user input.'''
class student:
	def __init__(self,name):
		self.name=name
	def display(self):
		print("name=",self.name)
#child class inheriting from parent class 
class MCAStudents(student):
	def __init__(self,name,semester):
		self.semester=semester
#call parent class constructor using super()
		super().__init__(name)
		self.semester=semester
	def showdetails(self):
		self.display()
		print("semester=",self.semester)
#main program
name=input("enter the student name:")
semester=input("enter the semester:")
#create object of child class
s=MCAStudents(name,semester)
print("student details are:") 
s.showdetails()

'''
output
enter the student name:Aiswarya
enter the semester:1
student details are:
name= Aiswarya
semester= 1
'''
