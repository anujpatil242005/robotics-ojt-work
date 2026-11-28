
import numpy as np
from kuka_rl_env import KukaReachEnv

env = KukaReachEnv()

print("\nKUKA CONTROLLED MOVEMENT TEST")
print("=============================")

# Test each of the seven arm joints separately
for joint_index in range(7):

    observation, info = env.reset()

    initial_position = observation[7:10].copy()

    # Create seven zero-valued actions
    action = np.zeros(7, dtype=np.float32)

    # Move only the selected joint
    action[joint_index] = 0.25

    # Apply the command for approximately one second
    for _ in range(12):
        observation, reward, terminated, truncated, info = (
            env.step(action)
        )

        if terminated or truncated:
            break

    final_position = observation[7:10].copy()

    movement = final_position - initial_position

    print(f"\nJoint {joint_index}:")
    print("Initial position:", np.round(initial_position, 4))
    print("Final position:  ", np.round(final_position, 4))
    print("Position change: ", np.round(movement, 4))
    print("Distance to target:", round(info["distance"], 4))

env.close()

print("\nControlled movement test completed.")
