#price = [1, 2, 3, 4, 5, 6, 7, 8]
#mapped_product = map(lambda product: product * 2, price)
#print(list(mapped_product))

#items = [2, 4, 6, 'cup', 'spoon', 8, 12, 'plate', 10.5, 12.2, 13.4, True, False]
#filtered_items = filter(lambda f: type(f) == int or type(f) == float and f <= 11, items)

#print(list(filtered_items))

numbers = [10, 15, 20, 25, 30, 35, 40]
#use map to square each elements in this list
#use filter to filter out any number greater than 700 and keep numbers less or equal tp 700
mapped_square = map(lambda square: square * square, numbers)
filtered_items = filter(lambda a: a <= 700, mapped_square)

filtered_num = filter(lambda s: s%2 !=0, filtered_items)
print(list(filtered_num))



