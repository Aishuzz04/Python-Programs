class student:
	def __init__(self,name,m1,m2):
		self.name=name
		self.m1=m1
		self.m2=m2
	def total(self):
		return self.m1+self.m2
	
name=input("enter name:")
m1=int(input("enter 1st mark:"))
m2=int(input("enter 2nd mark:"))
#create object
s1=student(name,m1,m2)
print("total marks=",s1.total())
'''
output
enter name:Aiswarya
enter 1st mark:87
enter 2nd mark:98
total marks= 185
'''
