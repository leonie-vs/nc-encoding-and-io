import csv

# 1. Create a function for pizza.csv that returns a list of dictionaries 
def create_pizza_dictionaries():
    pizzas = []
    with open('data/pizza.csv', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            pizzas.append(row)
    return pizzas

# Use the function to create and print a list of the pizzas in pizza.csv
pizza_menu = create_pizza_dictionaries()
print(pizza_menu)

# 2. Create a function that returns a list of all the ingredients of a given pizza
def get_ingredients(pizza):
    ingredients = []
    for pizza_type in pizza_menu:
        if pizza_type["Pizza"] == pizza:
            ingredients.append(pizza_type["Description"])
    return ingredients

print(get_ingredients('Capri'))

# 3. Create a function that returns a list of all the pizzas priced under £9.00 in ascending order of price
def get_cheap_pizzas():
    cheap_pizzas = []
    pizza_cost = 0
    for pizza_type in pizza_menu:
        pizza_cost = pizza_type['Cost']
        pizza_cost = float(pizza_cost.strip('£'))
        if pizza_cost < 9:
            cheap_pizzas.append(pizza_type)
    sorted_list = sorted(cheap_pizzas, key=lambda x:float(x['Cost'].strip('£')))
    return sorted_list

print(get_cheap_pizzas())

# 4. Create a function that writes a new pizza of your specification into the file
def add_new_pizza(new_pizza):
    with open('data/pizza.csv', 'a', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['Pizza', 'Cost', 'Description', 'Calories']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writerow(new_pizza)

pizza_hawaii = {
    'Pizza': 'Hawaii', 
    'Cost': '£9.50', 
    'Description': 'Cheese, tomato, ham, pineapple', 
    'Calories': '582kcal'
}
add_new_pizza(pizza_hawaii)

# 5. Write a function that increases each pizza price by 10% (rounded to nearest penny) and updates the CSV file
def increase_pizza_prices():

    increased_menu = create_pizza_dictionaries()

    for pizza_type in increased_menu:
        original_price = float(pizza_type['Cost'].strip('£'))
        increased_price = round(original_price * 1.10, 2)
        increased_price = f'£{increased_price}'
        pizza_type['Cost'] = increased_price

    with open('data/pizza.csv', 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['Pizza', 'Cost', 'Description', 'Calories']
        writer = csv.DictWriter(csvfile, fieldnames)
        writer.writeheader()
        writer.writerows(increased_menu)
    
    return increased_menu

increased_pizza_menu = increase_pizza_prices()
print(increased_pizza_menu)

    


    
        


            






