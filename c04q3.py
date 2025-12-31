''' Create a Python class named Student with two data members representing marks in two subjects (out of 100).
Define a method to display the total marks of a student.
Use operator overloading (+) to add the total marks of two Student objects and display the combined total.  Accept marks as user input.'''
class student:
	def __init__(self,m1,m2):
		self.m1=m1
		self.m2=m2
	def total(self):
		return self.m1+self.m2
#operator overtloading for +
	def __add__(self,other):
		total1=self.total()
		total2=other.total()
		return total1 + total2
#main program
print("enter the mark of 1st student:")
m11=int(input("mark for 1st subject:"))
m12=int(input("mark for 2nd subject:"))                                  
print("enter the mark of 2nd student:")
m21=int(input("mark for 1st subject:"))
m22=int(input("mark for 2nd subject:"))
s1=student(m11,m12)
s2=student(m21,m22)
#calculate individual totals
print("total marks of student1=",s1.total()) 
print("total marks of sdtudent2=",s2.total())
#using overloaded + operator
ctotal=s1+s2
print("the total mark",ctotal)

'''output
enter the mark of 1st student:
mark for 1st subject:78
mark for 2nd subject:98
enter the mark of 2nd student:
mark for 1st subject:54
mark for 2nd subject:65
total marks of student1= 176
total marks of sdtudent2= 119
the total mark 295
'''

