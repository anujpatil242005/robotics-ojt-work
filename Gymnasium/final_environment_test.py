
import numpy as np
from gymnasium.utils.env_checker import check_env

from kuka_rl_env import KukaReachEnv

print("\n================================")
print("KUKA RL FINAL ENVIRONMENT TEST")
print("================================")

# Create environment
env = KukaReachEnv()

# TEST 1: Gymnasium API validation
print("\nTEST 1: Gymnasium API")

check_env(env, skip_render_check=True)

print("PASS: Gymnasium API validation")

# TEST 2: Observation space
print("\nTEST 2: Observation Space")

observation, info = env.reset()

print("Observation shape:", observation.shape)
print("Expected shape:", (14,))

assert observation.shape == (14,)
assert env.observation_space.contains(observation)

print("PASS: Observation space")

# TEST 3: Action space
print("\nTEST 3: Action Space")

action = env.action_space.sample()

print("Action shape:", action.shape)

assert action.shape == (7,)
assert env.action_space.contains(action)

print("PASS: Action space")

# TEST 4: Reward and simulation
print("\nTEST 4: Reward Function")

for step in range(10):

    action = env.action_space.sample()

    observation, reward, terminated, truncated, info = (
        env.step(action)
    )

    assert np.isfinite(reward)
    assert env.observation_space.contains(observation)

    print(
        f"Step {step + 1}: "
        f"Distance={info['distance']:.3f}, "
        f"Reward={reward:.3f}, "
        f"Collision={info['collision']}"
    )

    if terminated or truncated:
        break

print("PASS: Reward and simulation")

# Final result
print("\n================================")
print("ALL INTEGRATED TESTS PASSED")
print("================================")

env.close()
