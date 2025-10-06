import json

# 1. Create a function that returns a list of dictionaries containing car data
def get_car_dictionaries():
    with open('data/cars.json', 'r', encoding='utf-16') as json_file:
        read_object = json.load(json_file)
    return read_object["Cars"]

cars = get_car_dictionaries()
print(cars)