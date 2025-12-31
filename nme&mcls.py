class student:
	def __init__(self,name,m1,m2):
		self.name=name
		self.m1=m1
		self.m2=m2
	def total(self):
		return self.m1+self.m2
	def display(self): 
		print("\nName: ",self.name) 
		print("Mark1:",self.m1)  
		print("Mark2: ",self.m2)  
name=input("enter name:")
m1=int(input("enter 1st mark:"))
m2=int(input("enter @nd mark:"))
#create object
s1=student(name,m1,m2)
print("Details of student:") 
s1.display()  
print("total marks=",s1.total())