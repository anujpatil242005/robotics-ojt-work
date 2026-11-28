
import numpy as np

def calculate_reward(old_distance, new_distance):

    # Check whether target has been reached
    if new_distance < 0.05:
        reward = 100

    # Robot moved closer to target
    elif new_distance < old_distance:
        reward = 5

    # Robot moved farther away
    elif new_distance > old_distance:
        reward = -5

    # Robot did not make progress
    else:
        reward = -1

    return reward


# Simulated distance measurements
old_distance = 0.50
new_distance = 0.30

reward = calculate_reward(old_distance, new_distance)

print("Old Distance:", old_distance)
print("New Distance:", new_distance)
print("Calculated Reward:", reward)


# Test different situations
print("\nTesting different scenarios:")

print("Reached target:",
      calculate_reward(0.10, 0.02))

print("Moved closer:",
      calculate_reward(0.50, 0.30))

print("Moved away:",
      calculate_reward(0.30, 0.60))

print("No movement:",
      calculate_reward(0.30, 0.30))
