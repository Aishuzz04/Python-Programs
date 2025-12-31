word = input("Enter a word: ")
result = word[0] + word[1:].replace(word[0], '$')
print("Result:", result)
