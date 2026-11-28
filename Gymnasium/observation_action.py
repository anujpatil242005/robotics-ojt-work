
import gymnasium as gym
from gymnasium import spaces
import numpy as np

# Observation space: 3 joint positions
observation_space = spaces.Box(
    low=-3.14,
    high=3.14,
    shape=(3,),
    dtype=np.float32
)

# Action space: 3 joint velocity commands
action_space = spaces.Box(
    low=-1.0,
    high=1.0,
    shape=(3,),
    dtype=np.float32
)

# Generate sample observation and action
observation = observation_space.sample()
action = action_space.sample()

print("Observation Space:", observation_space)
print("Action Space:", action_space)

print("\nSample Observation:", observation)
print("Sample Action:", action)

print("\nObservation valid:",
      observation_space.contains(observation))

print("Action valid:",
      action_space.contains(action))
