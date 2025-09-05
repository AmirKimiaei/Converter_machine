volume_units_in_Cubic_millimeter = {
    'mm^3' : 1,
    'cm^3' : 0.001,
    'dm^3' : 0.000001,
    'm^3' : 0.000000001,
    'yd^3' : 0.000000001307950619,
    'in^3' : 0.000061023744094732,
    'ft^3' : 0.000000035314666721,
    'l' : 0.000001,
    'dl' : 0.00001,
    'cl' : 0.0001,
    'ml' : 0.001,
    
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
    - 'l'  : liter
    - 'ml' : milliliter
    - 'cl' : centiliter
    - 'dl' : deciliter
    
    Example:
        converter_volume(1, 'cm^3', 'm^3')  # Returns 0.000001
    """
    
    if from_unit == to_unit:
        return value

    if from_unit not in volume_units_in_Cubic_millimeter or to_unit not in volume_units_in_Cubic_millimeter:
        raise ValueError("Invalid time unit")
    
    Cubic_millimeters = value * volume_units_in_Cubic_millimeter[from_unit]
    result = Cubic_millimeters / volume_units_in_Cubic_millimeter[to_unit]
    return int(result) if result.is_integer() else result