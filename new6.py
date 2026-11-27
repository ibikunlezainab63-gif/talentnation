#for c in range(1, 101):
    #if c % 5 == 0:
        #print(c)

#num = int(input("Enter a number: "))

#total_num = 0

#for i in range(1, num + 1):
    #total_num += i
#print(total_num)

word = (input("Enter a word: "))

reversed_word = ""

for i in range(len(word)-1, -1, -1):
    reversed_word == word[i]


if reversed_word:
    print(f"{word} is palindrome")
else:
    print(f"{word} is not palindrome")
    

