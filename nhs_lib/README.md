# NHS Robotics Helper Library

This collection of helper functions and classes makes programming the Alvik easier for beginner projects.

## Supported Peripherals

Below is the documentation for the components available in this system:

### 1. Buzzer (`nhs_robotics.Buzzer`)
A simplified interface for the SparkFun Qwiic Buzzer. It uses the Alvik's built-in I2C bus (`scl_pin=12`, `sda_pin=11`) and handles initial connection gracefully.

* **`set_frequency(new_frequency)`**: Sets the tone frequency in Hz.
* **`set_duration(new_duration_ms)`**: Sets how long the buzz lasts in milliseconds.
* **`on()` / `off()`**: Controls the buzzer state.
* **`play_effect(effect_number)`**: Plays built-in sound effects (e.g. `EFFECT_SIREN`, `EFFECT_YES`).

### 2. NanoLED
The Arduino Nano ESP32 onboard RGB LED can be controlled separately from the larger Alvik LEDs via the `nanoLed.py` utility.

* **Pins used:** RED (46), GREEN (0), BLUE (45)
* **`set_nano_led_color(r, g, b)`**: Sets the brightness for the RGB channels (values 0-255). It abstracts the active-low PWM logic so you can use standard RGB values.

### 3. SuperBot
*(General framework and advanced functionality wrappers. Please refer to your specific SuperBot abstraction scripts if they exist in your local extensions.)*

### 4. Button
Touch buttons and physical buttons on the robot are managed directly through Alvik’s API or standard digital reads:
* Use `alvik.get_touch_ok()`, `alvik.get_touch_cancel()`, etc. for built-in buttons.
* Standard `digital_read` handles external push buttons with pull-down resistors.

### 5. OLED
Support for Qwiic Micro OLED displays when attached to the I2C bus. Refer to the SparkFun Qwiic Micro OLED libraries in the `libs_on_github` folder for full Python documentation and API usage.

## Utilities

### `get_closest_distance(d1, d2, d3, d4, d5)`
A helper function found in `nhs_robotics.py` that takes five distance readings from the ToF sensors, filters out invalid (negative or zero) numbers, and returns the smallest valid reading. Returns `999` if no valid reading is found.
