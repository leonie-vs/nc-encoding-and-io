import json

# 1. Create a function that returns a list of dictionaries containing car data
def get_car_dictionaries():
    with open('data/cars.json', 'r', encoding='utf-16') as json_file:
        read_object = json.load(json_file)
    return read_object["Cars"]

cars = get_car_dictionaries()
print(cars)

# 2. Create a function that returns a collection of all car makes (no repeats)
def get_car_makes():
    car_makes = []
    for car_type in cars:
        car_makes.append(car_type['make'])
    return set(car_makes)

car_makes_list = get_car_makes()
print(car_makes_list)

# 3. Create a function that returns a list of cars under 20 years old (youngest to oldest)
def get_cars_under_twenty_years():
    cars_under_twenty = []
    for car_type in cars:
        if car_type['year'] > 2005:
            cars_under_twenty.append(car_type)
    sorted_list = sorted(cars_under_twenty, key=lambda x:x['year'], reverse=True)
    return sorted_list

new_cars = get_cars_under_twenty_years()
print(new_cars)
    

