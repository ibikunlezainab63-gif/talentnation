age = int(input("Enter your age: "))

if age < 13:
    print("You are a child")
elif age == 13 or age < 19:
    print("You are a teenager")
elif age == 20 or age < 59:
    print("You are an adult")
else:
    print("You are a senior man")
    


