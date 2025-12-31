numbers = input("Enter a list of integers separated by spaces: ")

num_list = [int(x) for x in numbers.split()]

# Store values greater than 100 in a new list
greater_than_100 = [x for x in num_list if x > 100]

# Display the result
print("Numbers greater than 100 are:", greater_than_100)
