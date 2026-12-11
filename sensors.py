import random

def get_sensor_data():
    temperature = random.randint(20, 50)
    humidity = random.randint(30, 90)
    gas_level = random.randint(10, 100)

    return temperature, humidity, gas_level