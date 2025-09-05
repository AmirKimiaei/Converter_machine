volume_units_in_Cubic_millimeter = {
    'mm^3' : 1,
    'cm^3' : 1000,
    'dm^3' : 1000000,
    'm^3' : 1000000000,
    'yd^3' : 764554857.984,
    'in^3' : 16387.064,
    'ft^3' : 28316846.592,
    'l' : 1000000,
    'dl' : 100000,
    'cl' : 10000,
    'ml' : 1000,
    
}
    
def converter_volume(value, from_unit, to_unit):
    """
    Converts a volume value from one unit to another.

    Supported units:
    - 'mm^3' : Cubic millimeter
    - 'cm^3' : Cubic centimeter
    - 'dm^3' : Cubic decimeter
    - 'm^3'  : Cubic meter
    - 'yd^3' : Cubic yard
    - 'in^3' : Cubic inch
    - 'ft^3' : Cubic foot
    - 'L'  : liter
    - 'cL' : centiliter
    - 'dL' : deciliter
    - 'mL' : milliliter
    
    Example:
        converter_volume(1, 'cm^3', 'm^3')  # Returns 0.000001
    """
    
    if from_unit == to_unit:
        return value

    if from_unit not in volume_units_in_Cubic_millimeter or to_unit not in volume_units_in_Cubic_millimeter:
        raise ValueError("Invalid volume unit")
    
    Cubic_millimeters = value * volume_units_in_Cubic_millimeter[from_unit]
    result = Cubic_millimeters / volume_units_in_Cubic_millimeter[to_unit]
    return int(result) if result.is_integer() else result