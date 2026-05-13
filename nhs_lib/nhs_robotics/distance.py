def get_closest_distance(d1, d2, d3, d4, d5):
    """
    Finds the minimum valid distance from the five ToF sensor zones.
    A valid reading is any positive number.
    """
    all_readings = [d1, d2, d3, d4, d5]
    valid_readings = [d for d in all_readings if d > 0]
    if not valid_readings:
        return 999
    return min(valid_readings)
