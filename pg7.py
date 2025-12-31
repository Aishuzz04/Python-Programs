names = input("Enter first names : ").split()
print("Number of names in the list:", len(names))
count_a = sum(name.lower().count('a') for name in names)
print("Total occurrences of 'a' in the list:", count_a)
