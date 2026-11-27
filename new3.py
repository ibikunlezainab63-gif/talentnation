number1 = int(input("Enter a number:"))
number2 = int(input("Enter a new number:"))
number3 = int(input("Enter another number:"))

if number1 > number2 and number2 > number3:
    print(f"{number1} is the highest number")
elif number2 > number1 and number1 > number3:
    print(f"{number2} is the hightest number")
else:
    print(f"{number3} is the hightest number")