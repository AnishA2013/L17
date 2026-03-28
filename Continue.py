num = int(input("Enter a number: "))

while num > 0:
    num -= 1

    if num == 5:
        continue
    else:
        print("Current number:", num)
print("Loop ended.")