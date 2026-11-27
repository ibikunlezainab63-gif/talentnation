def great_user(name, age):
    if  type(name) != str:
        return "The name should be a string"
    if name == '':
        return "please enter your name"
    if type(age) != int:
        return "The age should be an integer"
    if age < 1:
        return "The age should be greater than 0"
    else:
        return f"Hello, {name}! You are {age} years old."

print(great_user('Zainab', 25.1))

    
    
    