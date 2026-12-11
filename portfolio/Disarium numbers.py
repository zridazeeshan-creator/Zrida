def is_disarium(num):
    total = 0
    digits = str(num)

    for i in range(len(digits)):
        total += int(digits[i]) ** (i + 1)

    if total == num:
        return True
    else:
        return False


# Main program
number = int(input("Enter a number: "))

if is_disarium(number):
    print(number, "is a Disarium Number")
else:
    print(number, "is not a Disarium Number")