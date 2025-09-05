speed_units_in_meter_per_second = {
    'm/s' : 1,
    'km/s' : 1000,
    'km/h' : 0.277777777777777778,
    'mph' : 0.44704,
    'fps' : 0.3048,
    'ips' : 0.0254,
    'Ma' : 340.3,
    'c' : 299792458,
}
    
def converter_speed(value, from_unit, to_unit):
    """
    Converts a speed value from one unit to another.

    Supported units:
    - 'm/s' : meter per second
    - 'km/s' : kilometer per second
    - 'km/h' : kilometer per hour
    - 'mph'  : mile per hour
    - 'fps' : foot per hour
    - 'ips' : inch per hour
    - 'Ma' : mach
    - 'c'  : lightspeed
    
    Example:
        converter_speed(1, 'm/s', 'km/h')  # Returns 3.6
    """
    
    if from_unit == to_unit:
        return value

    if from_unit not in speed_units_in_meter_per_second or to_unit not in speed_units_in_meter_per_second:
        raise ValueError("Invalid speed unit")
    
    meter_per_seconds = value * speed_units_in_meter_per_second[from_unit]
    result = meter_per_seconds / speed_units_in_meter_per_second[to_unit]
    return int(result) if result.is_integer() else result