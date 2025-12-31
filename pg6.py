list1 = list(map(int, input("Enter first list of integers: ").split()))
list2 = list(map(int, input("Enter second list of integers: ").split()))

if len(list1) == len(list2):
    print("Both lists are of the same length.")
else:
    print("Lists are of different lengths.")

if sum(list1) == sum(list2):
    print("Both lists sum to the same value.")
else:
    print("Lists have different sums.")

common = set(list1) & set(list2)
if common:
    print("Common values in both lists:", common)
else:
    print("No common values found.")
