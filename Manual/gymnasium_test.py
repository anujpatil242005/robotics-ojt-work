
import gymnasium as gym

# Create a basic test environment
env = gym.make("CartPole-v1")

# Reset the environment
observation, info = env.reset()

print("Gymnasium is working!")
print("Initial observation:", observation)

# Perform 5 random actions
for step in range(5):
    action = env.action_space.sample()

    observation, reward, terminated, truncated, info = env.step(action)

    print(f"Step: {step + 1}")
    print("Action:", action)
    print("Reward:", reward)

    if terminated or truncated:
        observation, info = env.reset()

env.close()
