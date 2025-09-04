
def converter_temperature(value, from_unit, to_unit):
    """
    Converts a temperature value from one unit to another.

    Supported units:
    - 'C'  : celsius
    - 'F': fahrenheit
    - 'K'  : kelvin

    Example:
        converter_temperature(1, 'C', 'F')  # Returns 33.8
    """
    
    # Convert to Celsius first

    if from_unit == to_unit:
        return value

    if from_unit == 'F':
        value = (value - 32) * 5/9
    elif from_unit == 'K':
        value = value - 273.15

    # Convert from Celsius to target
    
    if to_unit == 'F':
        return value * 9/5 + 32
    
    elif to_unit == 'K':
        return value + 273.15
    
    elif to_unit == 'C':
        return value

    else:
        raise ValueError("Invalid temperature unit")

