length_units_in_millimeter = {
    'mm' : 1,
    'cm' : 0.1,
    'dm' : 0.01,
    'm' : 0.001,
    'km' : 0.000001,
    'mi' : 0.000000539956803455,
    'yd' : 0.001093613298337707,
    'in' : 0.03937007874015748,
    'ft' : 0.003280839895013123,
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
        raise ValueError("Invalid time unit")
    
    millimeters = value * length_units_in_millimeter[from_unit]
    result = millimeters / length_units_in_millimeter[to_unit]
    return int(result) if result.is_integer() else result

