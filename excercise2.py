#def letter_grade(score): 
    #if score < 0 or score > 100:
        #return "invalide score"
    #elif score >= 90:
        #return "A"
    #elif score >= 80:
        #return "B"
    #elif score >= 70:
        #return "C"
    #elif score >= 60:
        #return "D"
    #elif score >= 50:
        #return "E"
    ##else:
        #return "F"

#print(letter_grade(150))...

#def fizz_buzz(n):
    ###f n % 3 == 0 and n % 5 == 0:
        #return "fizzbuzz"
    #if n % 3 == 0:
        #return "fizz"
    #if n % 5 == 0:
        #return "buzz"
#print(fizz_buzz(10))


#   Define a function called greet that takes 3 parameters name, program and course 
# and returns 'Hello [name], welcome to [program]. Your first course is [course].
# assign a default value 'Talent nation' to program

#def greet(name, course, program = "Talent nation"):
    #return f'Hello, {name}, Welcome to {program}. Your first course is {course}'

#print(greet("Zainab", "python"))


#numbers = [2, 3, 6, 8, 9, 10, 12, 11, 13, 15, 16, 18, 20]
#def new_numbers(nums):
    #return nums % 2 != 0 and nums % 3 != 0
        

#a = list(filter(new_numbers, numbers))
#print(a)

#def check_even_odd(num):
    #if num % 2 == 0:
            #return "even"
    #else:
        #return "odd" 
#print(check_even_odd(9))
#def largest(a, b, c):
    #if a >= b and a >= c:
        #return a
   # elif b >= a and b >= c:
   #     return b
   # else:
    #    return c
#print(largest(5, 2, 8))   
#print(largest(10, 10, 3)) 

items = ['cat', 12, 'goat', 'fish', 15, 20, 'camel', 'elephant', 25, True, False]

#result = []
#for n in items:
   # if type(n) == str and (len(str(n))) < 4 or type(n) == bool:
   #     result.append(n)
#print(result)


def mix_items(n):
    if type(n) == str and len(str(n)) < 4 or type(n, bool):
        return True
    return False

d = filter(mix_items, items)
print(list(d))





    







