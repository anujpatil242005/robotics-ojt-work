
import gymnasium as gym
from gymnasium import spaces
import numpy as np


class TargetReachEnv(gym.Env):

    def __init__(self):
        super().__init__()

        # Define possible actions
        self.action_space = spaces.Discrete(3)

        # Define observations:
        # [current_position, target_position]
        self.observation_space = spaces.Box(
            low=np.array([0.0, 10.0], dtype=np.float32),
            high=np.array([10.0, 10.0], dtype=np.float32),
            dtype=np.float32
        )

        self.position = 0
        self.target = 10
        self.max_steps = 20
        self.current_step = 0

    def reset(self, seed=None, options=None):
        super().reset(seed=seed)

        self.position = 0
        self.current_step = 0

        observation = np.array(
            [self.position, self.target],
            dtype=np.float32
        )

        info = {}

        return observation, info

    def step(self, action):

        # Apply the selected action
        if action == 0:
            self.position -= 1

        elif action == 2:
            self.position += 1

        self.position = np.clip(self.position, 0, 10)

        self.current_step += 1

        # Calculate distance from target
        distance = abs(self.target - self.position)

        # Reward and termination
        if distance == 0:
            reward = 10.0
            terminated = True
        else:
            reward = -1.0
            terminated = False

        truncated = self.current_step >= self.max_steps

        observation = np.array(
            [self.position, self.target],
            dtype=np.float32
        )

        info = {"distance": distance}

        return observation, reward, terminated, truncated, info

    def close(self):
        pass


# Test the custom environment
if __name__ == "__main__":

    env = TargetReachEnv()

    observation, info = env.reset()

    print("Custom Gymnasium Environment Started!")
    print("Initial observation:", observation)

    for step in range(15):

        action = env.action_space.sample()

        observation, reward, terminated, truncated, info = env.step(action)

        print(
            f"Step: {step + 1} | "
            f"Action: {action} | "
            f"Position: {observation[0]} | "
            f"Reward: {reward}"
        )

        if terminated or truncated:
            print("Episode finished!")
            break

    env.close()
