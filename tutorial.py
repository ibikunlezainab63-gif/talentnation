# guess word
# 1. import random 
import random
import word
# 2. create a list of words
list_of_word = word.word
# 3. pick one word randomly
chosen_word = random.choice(list_of_word)
#print(chosen_word)
# 4. initialize attempt to be 3
attempt = 3
# 5. create a list containing underscre dependent on the length of the word
result = ["_"]  * len(chosen_word)
print(result)
# 6. print the list (result) of unerscores
# 7. a while loop that trackes if you haven't exhusted your attempt
while attempt > 0 and ("_" in result):
    #         guess= input a letter
    guess = input("Guess a letter: ").lower()
    if guess in chosen_word:
        for i in range(len(chosen_word)):
            if guess == chosen_word[i]:
                result[i] = guess
    else:
        attempt -= 1
    print(result)

if "_" not in result:
    print(f"The word is {chosen_word}, you win!")
else:
    print(f"The word is {chosen_word}, you lose!")