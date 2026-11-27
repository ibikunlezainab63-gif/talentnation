# sentence = input("Enter a word: ")

# duplicate = ""

# for ch in sentence:
#     if ch not in duplicate:
#         duplicate += ch

# print(duplicate)


sentence = input("Enter a sentence: ")

letters = 0
numbers = 0
space = 0
symbols = 0

for ch in sentence:
    if ch.isalpha():
        letters += 1
    elif ch.isdigit():
        numbers += 1
    elif ch.isspace():
        space += 1
    else:
        symbols += 1
print("letters:", letters)
print("numbers:", numbers)  
print("symbols:", symbols)
print("space:", space)






        