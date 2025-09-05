length_units_in_millimeter = {
    'mm' : 1,
    'cm' : 10,
    'dm' : 100,
    'm' : 1000,
    'km' : 1000000,
    'mi' : 1609344,
    'yd' : 914.4,
    'in' : 25.4,
    'ft' : 304.8,
}
    
def converter_length(value, from_unit, to_unit):
    """
    Converts a length value from one unit to another.

    Supported units:
    - 'mm' : millimeter
    - 'cm' : centimeter
    - 'dm' : decimeter
    - 'm'  : meter
    - 'km' : kilometer
    - 'mi' : mile
    - 'yd' : yard
    - 'in' : inch
    - 'ft' : foot

    Example:
        converter_length(1, 'cm', 'm')  # Returns 0.01
    """
    
    if from_unit == to_unit:
        return value

    if from_unit not in length_units_in_millimeter or to_unit not in length_units_in_millimeter:
        raise ValueError("Invalid length unit")
    
    millimeters = value * length_units_in_millimeter[from_unit]
    result = millimeters / length_units_in_millimeter[to_unit]
    return int(result) if result.is_integer() else result

