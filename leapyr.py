from datetime import datetime
cy=datetime.now().year
fy=int(input("enter the final year"))
c=0
for i in range(cy,fy+1):
	if (i%4==0 and i%100!=0) or (i%400==0):
		print("the leap years are:",i)
		c=c+1
if(c==0):
	print("no leap year found")

