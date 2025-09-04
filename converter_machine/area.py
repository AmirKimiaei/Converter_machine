length_units_in_Square_millimeter = {
    'mm^2' : 1,
    'cm^2' : 0.01,
    'dm^2' : 0.0001,
    'm^2' : 0.000001,
    'km^2' : 0.000000000001,
    'ha' : 0.0000000001,    
    'mi^2' : 0.00000000000386102,
    'yd^2' : 0.000001195992246301,
    'in^2' : 0.0015500031000062,
    'ft^2' : 0.000010763910416709,
}
    
def converter_length(value, from_unit, to_unit):
    """
    Converts a length value from one unit to another.

    Supported units:
    - 'mm^2' : Square millimeter
    - 'cm^2' : Square centimeter
    - 'dm^2' : Square decimeter
    - 'm^2'  : Square meter
    - 'km^2' : Square kilometer       
    - 'mi^2' : Square mile
    - 'yd^2' : Square yard
    - 'in^2' : Square inch
    - 'ft^2' : Square foot
    - 'ha' : hectare 
    
    Example:
        converter_length(1, 'cm^2', 'm^2')  # Returns 0.0001
    """
    
    if from_unit == to_unit:
        return value

    if from_unit not in length_units_in_Square_millimeter or to_unit not in length_units_in_Square_millimeter:
        raise ValueError("Invalid time unit")
    
    Square_millimeters = value * length_units_in_Square_millimeter[from_unit]
    result = Square_millimeters / length_units_in_Square_millimeter[to_unit]
    return int(result) if result.is_integer() else result
