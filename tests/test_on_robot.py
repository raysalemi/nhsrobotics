#!/usr/bin/env python3
"""
Test script designed to be run directly on the Arduino Alvik to verify
nhs_robotics functionality on actual hardware.
"""

import sys
import time

try:
    from nhs_robotics import get_closest_distance, Buzzer
except ImportError as e:
    print(f"FAILED: Could not import from nhs_robotics: {e}")
    sys.exit(1)

def run_tests():
    print("Running hardware tests for nhs_robotics...")

    # Test distance logic (software test)
    print("Testing get_closest_distance...")
    res = get_closest_distance(10, 20, 5, 15, 25)
    if res != 5:
        print(f"FAILED: Expected 5, got {res}")
    else:
        print("PASSED: get_closest_distance logic")

    # Test buzzer instantiation (hardware test, expects I2C)
    print("Instantiating Buzzer...")
    try:
        b = Buzzer()
        if b._buzzer is None:
            print("WARNING/FAILED: Buzzer object failed to initialize. Make sure the Alvik and Buzzer are connected via I2C.")
        else:
            print("PASSED: Buzzer instantiated successfully on I2C bus.")

            # Optionally play a small effect if buzzer is connected
            print("Playing test effect...")
            b.play_effect(b.EFFECT_YES)
            time.sleep(1)
            b.off()
    except Exception as e:
        print(f"FAILED: Error while creating/using Buzzer: {e}")

    print("Hardware tests complete.")

if __name__ == "__main__":
    run_tests()
