
import time
import numpy as np
import pybullet as p

from kuka_rl_env import KukaReachEnv


# Create environment with graphical display
env = KukaReachEnv(render_mode="human")

try:
    observation, info = env.reset()

    print("KUKA GUI started!")
    print("Initial distance:", info["distance"])

    # Run 500 random actions
    for step in range(500):

        # Generate random joint velocity commands
        action = env.action_space.sample()

        observation, reward, terminated, truncated, info = (
            env.step(action)
        )

        print(
            f"Step: {step + 1} | "
            f"Distance: {info['distance']:.3f} m | "
            f"Reward: {reward:.3f}"
        )

        # Slow down the output
        time.sleep(0.02)

        if terminated or truncated:
            print("Episode finished. Resetting...")

            observation, info = env.reset()

finally:
    env.close()
    print("KUKA simulation closed.")
