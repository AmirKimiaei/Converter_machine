data_units_in_bit = {
    'bit' : 1,
    'B' : 0.125,
    'KB' : 0.0001220703,
    'MB' : 0.0000001192092895,
    'GB' : 0.0000000001164153218,
    'TB' : 0.0000000000001136868377,
    'PB' : 0.0000000000000001110223024,
}
    
def converter_data(value, from_unit, to_unit):
    """
    Converts a data value from one unit to another.

    Supported units:
    - 'b' : bit
    - 'B' : byte
    - 'KB' : kilobyte
    - 'MB' : megabyte
    - 'GB'  : gigabyte
    - 'TB' : terabyte
    - 'PB' : petabyte
    
    Example:
        converter_data(1, 'b', 'B')  # Returns 0.125
    """
    
    if from_unit == to_unit:
        return value

    if from_unit not in data_units_in_bit or to_unit not in data_units_in_bit:
        raise ValueError("Invalid time unit")
    
    bits = value * data_units_in_bit[from_unit]
    result = bits / data_units_in_bit[to_unit]
    return int(result) if result.is_integer() else result