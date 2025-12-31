students=("Aiswarya","Adithyan","Amrutha")
print(students)
print("the last name is")
print(students[-1])

#1 new tuple
tup1=(1,2,3,4)
print(tup1)
#2 
print(tup1[1])

#3
print(tup1[-1])

#4 
tup2=("a","b","c","d")
print(tup2)

#5
tup3=tup1 + tup2
print(tup3)

#6
del tup2

#7
fruits=("apple","banana","cherry","kiwi","grapes","mango")
print(fruits[2:5])
print(fruits[4:])
 
#10
if "cherry" in fruits:
	print("cherry is in the tuple")
	
rev=fruits[::-1]
print(rev)

y=list(fruits)
y.append("orange")
fruits=tuple(y)
print(fruits)

x=list(fruits)
x[1]="pear"
fruits=tuple(x)
print(fruits)

z=list(fruits)
z.remove("apple")
fruits=tuple(z)
print(fruits)


