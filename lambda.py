#write a program to add three nos. using lambda function
x=lambda a,b,c:a+b+c
print(x(1,2,3))

#to find the palindrome 
def palindrome(x):
	length=len(x)
	for i in range (0,length):
		if(x[i]!=x[length-i-1]):
			print("not palindrome")
			return
	print("palindrome")
x=input("enter a string")
palindrome(x)
#find the largest of three nuimbers
a=int(input("enter a number"))
b=int(input("enter a number"))
c=int(input("enter a number"))
def largest(a,b,c):
	if(a>b and a>c):
		return a
	elif(b>c):
		return b
	else:	
		return c
print("the largest number is:",largest(a,b,c))


square_area = lambda side: side * side
rectangle_area = lambda length, breadth: length * breadth
triangle_area = lambda base, height: 0.5 * base * height
side = float(input("Enter side of square: "))
length = float(input("Enter length of rectangle: "))
breadth = float(input("Enter breadth of rectangle: "))
base = float(input("Enter base of triangle: "))
height = float(input("Enter height of triangle: "))
print("Area of square:", square_area(side))
print("Area of rectangle:", rectangle_area(length, breadth))
print("Area of triangle:", triangle_area(base, height))

# (a) Generate positive list of numbers from a given list of integers
numbers = [int(x) for x in input("Enter integers separated by spaces: ").split()]
positive_numbers = [x for x in numbers if x > 0]
print("Positive numbers:", positive_numbers)

# (b) Square of N numbers
N = int(input("Enter N: "))
squares = [x**2 for x in range(1, N + 1)]
print("Squares of N numbers:", squares)

# (c) Form a list of vowels selected from a given word
word = input("Enter a word: ")
vowels = [ch for ch in word if ch.lower() in 'aeiou']
print("Vowels in the word:", vowels)

# (d) List ordinal value of each element of a word
word2 = input("Enter another word: ")
ordinal_values = [ord(ch) for ch in word2]
print("Ordinal values of each character:", ordinal_values)


