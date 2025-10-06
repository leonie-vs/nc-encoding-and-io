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
    cars = get_car_dictionaries()
    car_makes = []
    for car_type in cars:
        car_makes.append(car_type['make'])
    return set(car_makes)

car_makes_list = get_car_makes()
print(car_makes_list)