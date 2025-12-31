''' Create a class Rectangle with attributes length and width. Overload < operator to compare area of two rectangles.'''
class rectangle:
	def __init__(self,length,width):
		self.length=length
		self.width=width
	def area(self):
		return self.length * self.width
#operator overloading <
	def __lt__(self,other):
		return self.area()<other.area()
print("enter the measurements of 1st rectangle")
l1=int(input("enter length of rectangle:"));
w1=int(input("enter width of the rectangle:"));
print("enter the measurements of 2nd rectangle")
l2=int(input("enter length of rectangle:"));
w2=int(input("enter width of the rectangle:"));
r1=rectangle(l1,w1)
r2=rectangle(l2,w2)
if(r1<r2):
	print("area of 1st rectangle less than second rectangle")
else:
	print("area of 2nd rectangle less than 1st rectangle")
	
'''
output

enter the measurements of 1st rectangle
enter length of rectangle:2
enter width of the rectangle:4
enter the measurements of 2nd rectangle
enter length of rectangle:6
enter width of the rectangle:8
area of 1st rectangle less than second rectangle
'''
