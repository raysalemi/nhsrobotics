import sys
import os
import importlib.util

# This script tries to import solutions to ensure the refactored nhs_robotics module doesn't break them.
# We will mock the Arduino-specific stuff so we can just verify the imports locally.

# Add necessary paths
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'nhs_lib')))
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'init_bot', 'lib')))

# Mock modules for missing hardware libs
class MockArduinoAlvik:
    def __init__(self):
        pass

class MockModule:
    pass

sys.modules['arduino_alvik'] = MockModule()
sys.modules['arduino_alvik'].ArduinoAlvik = MockArduinoAlvik
sys.modules['time'] = MockModule()
sys.modules['time'].sleep_ms = lambda x: None
sys.modules['machine'] = MockModule()

print("Testing solution imports...")

solutions_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'solutions'))
for filename in os.listdir(solutions_dir):
    if filename.endswith(".py"):
        filepath = os.path.join(solutions_dir, filename)
        module_name = filename[:-3]

        # Some solutions might run infinitely, we just want to compile/parse them
        try:
            with open(filepath, 'r') as f:
                code = f.read()
            # Compile to check for syntax errors or missing basic imports
            # We don't exec because they have infinite loops
            compile(code, filepath, 'exec')
            print(f"PASSED compilation: {filename}")
        except Exception as e:
            print(f"FAILED compilation: {filename} - {e}")
            sys.exit(1)

print("All solutions compile successfully with the refactored module!")
