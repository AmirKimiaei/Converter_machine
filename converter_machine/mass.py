mass_units_in_millimeter = {
    'mg' : 1,
    'g' : 0.001,
    'kg' : 0.000001,
    't' : 0.000000001,
    'lb' : 0.000002204622621848
}
    
def converter_mass(value, from_unit, to_unit):
    """
    Converts a mass value from one unit to another.

    Supported units:
    - 'mg' : milligram
    - 'g' : gram
    - 'kg' : kilogram
    - 't'  : mtonne
    - 'lb' : pound

    Example:
        converter_mass(1000, 'g', 'kg')  # Returns 1
    """
    millimeters = value * mass_units_in_millimeter[from_unit]
    result = millimeters / mass_units_in_millimeter[to_unit]
    return int(result) if result.is_integer() else result

