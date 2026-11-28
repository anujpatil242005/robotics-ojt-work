
import numpy as np
from kuka_rl_env import KukaReachEnv

env = KukaReachEnv()

print("\nKUKA ACTION SPACE VALIDATION")
print("----------------------------")

observation, info = env.reset()

print("Action space shape:", env.action_space.shape)
print("Minimum action:", env.action_space.low)
print("Maximum action:", env.action_space.high)

all_valid = True

# Generate and test 100 actions
for step in range(100):

    action = env.action_space.sample()

    # Check action dimensions
    if action.shape != (7,):
        print("Invalid action shape at step:", step + 1)
        all_valid = False
        break

    # Check numerical values
    if not np.all(np.isfinite(action)):
        print("Invalid numerical values at step:", step + 1)
        all_valid = False
        break

    # Check Gymnasium action boundaries
    if not env.action_space.contains(action):
        print("Action outside declared space:", step + 1)
        all_valid = False
        break

    # Send action to the environment
    observation, reward, terminated, truncated, info = (
        env.step(action)
    )

    if terminated or truncated:
        observation, info = env.reset()

print("\nVALIDATION RESULT")

if all_valid:
    print("SUCCESS: All 100 actions are valid.")
else:
    print("FAILED: Action space needs correction.")

env.close()
