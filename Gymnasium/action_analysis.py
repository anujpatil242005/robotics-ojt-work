
from kuka_rl_env import KukaReachEnv

import numpy as np

env = KukaReachEnv()

print("KUKA ACTION SPACE ANALYSIS")
print("-" * 40)

print("Number of actions:", env.action_space.shape[0])
print("Minimum action:", env.action_space.low)
print("Maximum action:", env.action_space.high)

print("\nGenerating sample actions:")

for i in range(5):

    action = env.action_space.sample()

    print(f"\nSample {i + 1}")

    for joint, value in enumerate(action):
        velocity = value * env.max_joint_velocity

        print(
            f"Joint {joint + 1}: "
            f"Action = {value:.3f}, "
            f"Velocity = {velocity:.3f} rad/s"
        )

env.close()