class student:
	def __init__(self,name,rollno,marks):
		self.name=name
		self.rollno=rollno
		self.marks=marks
	def display(self):
		print("name=",self.name)
		print("roll number=",self.rollno)
		print("marks=",self.marks)
	def updatemarks(self,newmarks):
		self.marks=newmarks	
		
name=input("enter student name:")
rollno=input("enter roll number:")
marks=int(input("enter marks:"))
#create student object
s1=student(name,rollno,marks)
#display the initial details
s1.display()
#update marks
newmarks=int(input("enter new marks to update:"))
s1.updatemarks(newmarks)
#display updated details
s1.display()
