
import numpy as np

from kuka_rl_env import KukaReachEnv

env = KukaReachEnv()

print("\nKUKA OBSERVATION SPACE VALIDATION")
print("--------------------------------")

observation, info = env.reset()

print("Observation shape:", observation.shape)
print("Declared shape:", env.observation_space.shape)

all_valid = True

# Check initial observation
if env.observation_space.contains(observation):
    print("Initial observation: VALID")
else:
    print("Initial observation: INVALID")
    all_valid = False

# Test multiple simulation steps
for step in range(100):

    action = env.action_space.sample()

    observation, reward, terminated, truncated, info = (
        env.step(action)
    )

    # Check numerical values
    if not np.all(np.isfinite(observation)):
        print("Invalid numerical values at step:", step + 1)
        all_valid = False
        break

    # Check declared observation boundaries
    if not env.observation_space.contains(observation):
        print("Observation outside space at step:", step + 1)
        print("Observation:", observation)
        all_valid = False
        break

    if terminated or truncated:
        observation, info = env.reset()

print("\nVALIDATION RESULT")

if all_valid:
    print("SUCCESS: All tested observations are valid.")
else:
    print("FAILED: Observation space needs correction.")

env.close()
