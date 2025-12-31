numbers = input("Enter integers separated by spaces: ")
num_list = [int(x) for x in numbers.split()]
odd_numbers = [x for x in num_list if x % 2 != 0]
print("List after removing even numbers:", odd_numbers)
