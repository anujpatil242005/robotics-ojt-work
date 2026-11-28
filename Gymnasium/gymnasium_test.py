import gymnasium as gym

env = gym.make("CartPole-v1")

observation, info = env.reset()

print("Gymnasium is working!")
print("Initial observation:", observation)

for step in range(5):
    action = env.action_space.sample()

    observation, reward, terminated, truncated, info = env.step(action)

    print("Step:", step + 1)
    print("Action:", action)
    print("Reward:", reward)

    if terminated or truncated:
        observation, info = env.reset()

env.close()