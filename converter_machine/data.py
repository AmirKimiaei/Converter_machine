data_units_in_bit = {
    'b' : 1,
    'B' : 8,
    'KB' : 8192,
    'MB' : 8388608,
    'GB' : 8589934592,
    'TB' : 8796093022208,
    'PB' : 8796093022208,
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
        raise ValueError("Invalid data unit")
    
    bits = value * data_units_in_bit[from_unit]
    result = bits / data_units_in_bit[to_unit]
    return int(result) if result.is_integer() else result