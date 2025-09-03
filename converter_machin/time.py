
    # s = second, min = minute, h = hour, d = day, wk = week, yr = year 
    #exampel for time_value : (60,'s','yr')
    
time_units_in_seconds = {
    's' : 1,
    'min': 60,
    'h' : 3600,
    'd' : 86400,
    'wk': 604800,
    'yr': 31536000
}
    
def converter_time(value, from_unit, to_unit):
    seconds = value * time_units_in_seconds[from_unit]
    result = seconds / time_units_in_seconds[to_unit]
    return result