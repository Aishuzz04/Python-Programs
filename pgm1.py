a=int(input("enter a number to check +ve,-ve,zero:"))
if a>0:
	print("the number is positive")
elif a<0:
	print("the number is negative")
else:
	print("the number is zero")
	
	
#odd or even
if a%2==0:
	print("the number is even")
else:
	print("the number is odd")
	
	
#n natural nos.
lim=int(input("enter a limt:"))
i=1
while i<=lim:
	print(i)
	i=i+1
	
	
#sum of digit an reverse
a=int(input("enter a number:"))
add=0
while(a>0):
	r=int(a%10)
	add=add+r
	rev=(rev*10)+r
	a=a/10
print("sum of digits",add)
print("reverse of a number",rev)	

	
#multiplication table
n=int(input("enter a number:"))
i=1
while(i<=10):
	print(i,"*",n,"=" ,i*n)
	i=i+1
#largest of two no.
n1=10
n2=80
if n1>n2:
	print(n1,"is the largest humber")
else:
	print(n2,"is the largest number")
	
#largest of 3 no.
a1=12
a2=32
a3=4
if a1>a2:
	if a1>a3:
		print(a1,"is the largest number")
	else:
		print(a3,"is the largest number")
elif a2>a3:
	print(a2,"is the largest number")
else:
	print(a3,"is the largest number")
