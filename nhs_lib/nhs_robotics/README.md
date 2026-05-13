# NHS Robotics Helper Library

This module is a collection of helper functions and classes to make programming the Alvik easier for beginner projects.

## Functionality

### `get_closest_distance(d1, d2, d3, d4, d5)`
Finds the minimum valid distance from the five ToF sensor zones. It takes five distance readings, filters out any readings that are not positive numbers, and returns the smallest valid reading. If no valid readings are found, it returns `999`.

### `Buzzer`
A simplified interface for the SparkFun Qwiic Buzzer to make it easier to use for beginner robotics projects. It uses the Alvik's own I2C bus.

#### I2C Usage
The `Buzzer` class strictly connects via I2C using the `MicroPythonI2C` driver from the `qwiic_i2c` library. It initializes the connection with `scl_pin=12` and `sda_pin=11` by default and attaches the buzzer with this specific pattern, setting its volume to LOW.

#### Methods
- `__init__(scl_pin=12, sda_pin=11)`: Initializes the buzzer connection.
- `set_frequency(new_frequency)`: Sets the frequency (pitch) of the tone in Hertz (Hz).
- `set_duration(new_duration_ms)`: Sets how long the buzz will last in milliseconds.
- `on()`: Turns the buzzer on with the currently set frequency and duration.
- `off()`: Immediately turns the buzzer off.
- `play_effect(effect_number)`: Plays a pre-programmed sound effect.

#### Constants Available
Notes:
- `NOTE_C4`
- `NOTE_G3`
- `NOTE_A3`
- `NOTE_B3`
- `NOTE_REST`

Effects:
- `EFFECT_SIREN = 0`
- `EFFECT_YES = 2`
- `EFFECT_NO = 4`
- `EFFECT_LAUGH = 6`
- `EFFECT_CRY = 8`
