time_units_in_seconds = {
    's' : 1,
    'min': 60,
    'h' : 3600,
    'd' : 86400,
    'wk': 604800,
    'yr': 31536000
}
    
def converter_time(value, from_unit, to_unit):
    """
    Converts a time value from one unit to another.

    Supported units:
    - 's'  : seconds
    - 'min': minutes
    - 'h'  : hours
    - 'd'  : days
    - 'wk' : weeks
    - 'yr' : years

    Example:
        converter_time(60, 's', 'min')  # Returns 1
    """
    if from_unit == to_unit:
        return value

    if from_unit not in time_units_in_seconds or to_unit not in time_units_in_seconds:
        raise ValueError("Invalid time unit")

    seconds = value * time_units_in_seconds[from_unit]
    result = seconds / time_units_in_seconds[to_unit]
    return int(result) if result.is_integer() else result

