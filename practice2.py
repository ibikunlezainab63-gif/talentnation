'''def brew_coffee():
    print("grindng espresso coffee...")
    print("brewing coffee...")
    print("coffee is ready")

brew_coffee()'''

'''def print_label(name):
    print("name_on_cup:" + name)

print_label("Alice")
print_label("Bob")'''

'''def order_drink(drink, size):
    print("dispensing" + " " + size + " " + drink)

order_drink("espresso", "large")'''


'''cups_ordered = 3
price_per_cup = 4.50
customer_receipt = ""'''

'''def calculate_price(count,cost):
    total = count * cost
    return total

customer_receipt = calculate_price(cups_ordered, price_per_cup)'''

'''def add_tax(subtotal):
    return subtotal
final_total = add_tax(10.0)
print(final_total)'''

'''def make_custom_drink(base_drink, milk_type, sugar_packets):
    # Assemble the descriptive string step-by-step
    description = f"{base_drink} with {milk_type} milk"
    
    if sugar_packets > 0:
        description = description + f" and {sugar_packets} sugar packets"
        
    return description

# Generate distinct order strings
order1 = make_custom_drink("Latte", "almond", 2)
order2 = make_custom_drink("Cappuccino", "whole", 0)

print(order1) # "Latte with almond milk and 2 sugar packets"
print(order2) # "Cappuccino with whole milk"'''

'''def mix_ingredients(liquid, powder):
    print("mixing " + liquid + " " + "with" + " " + powder
        mix_ingredients("milk", "cocoa")'''


def make_cake(name, sugar_quantity, milk_type, flavor):
    if sugar_quantity < 0:
                return f'invalid sugar quantity'
    if sugar_quantity == 1:
            return f'{name}: {flavor} cake with {milk_type} milk and {sugar_quantity} cup of sugar'
    elif sugar_quantity > 1:
            return f'{name}: {flavor} cake with {milk_type} milk and {sugar_quantity} cups of sugar'
    else: 
            return f' {name}: {flavor} cake with {milk_type} milk and no sugar'
    

print (make_cake("Zainab", -5, "full cream", "Vanilla"))

print (make_cake("Qudroh", 3, "evaporated", "Strawb"))

print (make_cake("Tosin", 1, "almond", "Chocolate"))


double_espresso_shots = lambda single_shots: single_shots * 2
print(double_espresso_shots(2))






