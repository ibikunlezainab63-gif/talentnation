sentence = input("Enter a sentence: ").strip()

capitalized = ""
new_word = True

for ch in sentence:
    if ch == " ":
        capitalized += ch
        new_word = True

    else:
        if new_word and ch >= 'a' and ch <= 'z':
            ch = chr(ord(ch)-32)

        capitalized += ch
        new_word = False

print(capitalized)

