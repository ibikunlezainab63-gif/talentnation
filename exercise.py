#numbers = [20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 97.5]

#def greater_number(numbers):
    #return numbers > 60

#num_greater = list(filter(greater_number, numbers))
#print(num_greater)

#def odd_num(numbers):
    #return numbers%2 != 0

#num_odds = list(filter(odd_num, numbers))
#print(num_odds)

animals = ('cat', 'dog', 'lion', 'goat', 'snake', 'camel', 'elephant')
def ani_length(zoo):
    return len(zoo) > 4

a = list(filter(ani_length, animals))
print(a)

def sorting_animals(new_zoo):
    return len(new_zoo)

b = list(sorted(animals, key = sorting_animals, reverse = True))
print(b)


animals = [10, 20, 30, 40]

def num_dollarz(animal):
    return "$" + str(animal)

d = list(map(num_dollarz, animals ))
print(d)


#for Q in range(10):
    #print("Sorry Qudroh")

i = 0
while i < 10:
    print("Sorry Qudroh")
    i += 1

         


