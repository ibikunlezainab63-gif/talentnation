word = input("Enter a word:")

is_palindrome = True

f = 0
l = len(word) -1

while f < l:
    if word[f] != word[l]:
        is_palindrome = False
        break
    f += 1
    l -= 1
if is_palindrome:
    print(f"{word} is a palindrome")
else:
    print(f"{word} is not a palindrome")
    
