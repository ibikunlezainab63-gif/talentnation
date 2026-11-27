def make_cake():
    #name = ''
    name = input('What is your name?: ')
    while not name.isalpha():
        print('Kindly enter a valid name.')
        name = input('What is your name?: ')

    #flavor = ''
    flavor = input('What flavor of cake do you want?: ')
    while not flavor.isalpha():
        print('Kindly enter a valid flavor type.')
        flavor = input('What flavor of cake do you want?: ')

    #milk_type = ''
    milk_type = input('What type of milk do you want?: ')
    while milk_type.isdigit():
        print('Kindly enter a valid milk type.')
        milk_type = input('What type of milk do you want?: ')


    
    sugar_quantity = int(input('How many cups of sugar do you want?: '))
    if sugar_quantity < 0:
        return 'Invalid sugar quantity'
    elif milk_type.isdigit():
            print('Kindly enter a valid sugar quantity.')
            milk_type = input('What type of sugar quantity do you want?: ')
        
    
    elif sugar_quantity == 1:
        return f'{name}: {flavor} cake with {milk_type} milk and {sugar_quantity} cup of sugar'
    elif sugar_quantity > 1:
        return f'{name}: {flavor} cake with {milk_type} milk and {sugar_quantity} cups of sugar'
    else:
        return f'{name}: {flavor} cake with {milk_type} milk and no sugar'


print(make_cake())
customer_1_order = make_cake()
customer_2_order = make_cake()
customer_3_order = make_cake()
print(customer_1_order)
print(customer_2_order)
print(customer_3_order)