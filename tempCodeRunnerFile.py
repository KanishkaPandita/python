""" Convert temperature between Celsius and Fahrenheit """
def celsius_to_fahrenheit(celsius):
    """ Convert Fahrenheit to Fahrenheit """
    return (celsius *9/5) + 32
def fahrenheit_to_celsius( fahrenheit):
    """ Convert Fahrenheit to Celsius """
    return (fahrenheit - 32) * 5/9

#constants
FREEZING_POINT_CELSIUS = 0
FREEZING_POINT_FAHRENHEIT = 32
BOILING_POINT_CELSIUS = 100
BOILING_POINT_FAHRENHEIT = 212

import module
# help(module)

module.celsius_to_fahrenheit(100)
print(module.celsius_to_fahrenheit(100))
print(module.fahrenheit_to_celsius(32))

print(module.FREEZING_POINT_CELSIUS)
print(module.FREEZING_POINT_FAHRENHEIT)
print(module.BOILING_POINT_CELSIUS)
print(module.BOILING_POINT_FAHRENHEIT)