import numpy as np  # For numerical calculations# Import required libraries
import time  # For measuring response times
# Define a function to measure the response time of commands
def check_response_time(command):
    """Simulates command execution and measures response time."""
    start_time = time.time()
    if command == "rotate_joint":
        time.sleep(0.18)  # Simulate delay for rotate_joint(modified to reflect increased response time)
    elif command == "move_arm":
        time.sleep(0.1)  # Simulate moderate response time
    elif command == "adjust_grip":
        time.sleep(0.09)  # Simulate fast response time
    response_time = time.time() - start_time
    return response_time
# List of commands to test
commands = ["move_arm", "rotate_joint", "adjust_grip"]

# Measure and print response times for each command
print("Testing initial command response times:")
for cmd in commands:
    response_time = check_response_time(cmd)
    print(f"{cmd} response time: {round(response_time, 3)} seconds")