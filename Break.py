word = input("Enter a word: ")
char = input("Enter a character to find in the word: ")

for i in word:
    if i == char:
        print(f"Found '{char}' in '{word}'")
        break
    else:
        print(f"'{char}' not found.")