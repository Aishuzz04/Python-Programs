a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
if a > b and a > c:
    biggest = a
elif b > a and b > c:
    biggest = b
else:
    biggest = c
if a < b and a < c:
    smallest = a
elif b < a and b < c:
    smallest = b
else:
    smallest = c
print("Biggest number is:", biggest)
print("Smallest number is:", smallest)

# Function to generate Fibonacci series
def fibonacci(n):
    fib_series = []
    a, b = 0, 1
    for i in range(n):
        fib_series.append(a)
        a, b = b, a + b
    return fib_series

# Main program
n = int(input("Enter the number of terms: "))

# Function call and display result
print("Fibonacci Series:", fibonacci(n))

# Function to find factorial using recursion
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

# Main program
num = int(input("Enter a number: "))

if num < 0:
    print("Factorial does not exist for negative numbers.")
else:
    print("Factorial of", num, "is:", factorial(num))

#pyramid
n = int(input("Enter number of steps: "))

for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(i * j, end=" ")
    print()

#Count the occurrence of characters 
string = input("Enter a string: ")

freq = {}

for char in string:
    if char in freq:
        freq[char] += 1
    else:
        freq[char] = 1
print("Character frequency:")
for key, value in freq.items():
    print(f"{key} : {value}")

#Add ‘ing’ at the end of a given string. If it already ends with ‘ing’, then add ‘ly’ 

string = input("Enter a string: ")

if string.endswith('ing'):
    string = string + 'ly'
else:
    string = string + 'ing'

print("Modified string:", string)


# return length of longest word.
words = input("Enter words separated by spaces: ").split()

longest_word = max(words, key=len)

print("The longest word is:", longest_word)
print("Length of the longest word:", len(longest_word))


#pattern using nested loop 
n = int(input("Enter number of rows: "))

for i in range(1, n + 1):
    for j in range(i):
        print("*", end=" ")
    print()

for i in range(n - 1, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()