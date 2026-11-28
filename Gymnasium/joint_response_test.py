
import numpy as np
import pybullet as p

from kuka_rl_env import KukaReachEnv

env = KukaReachEnv()

print("\nKUKA JOINT RESPONSE TEST")
print("========================")

for joint_index in range(7):

    observation, info = env.reset()

    initial_angles = np.array([
        p.getJointState(env.robot, i)[0]
        for i in range(7)
    ])

    action = np.zeros(7, dtype=np.float32)
    action[joint_index] = 0.25

    for _ in range(12):
        env.step(action)

    final_angles = np.array([
        p.getJointState(env.robot, i)[0]
        for i in range(7)
    ])

    change = final_angles - initial_angles

    print(f"\nJoint J{joint_index}")
    print(f"Initial angle: {initial_angles[joint_index]:.4f} rad")
    print(f"Final angle:   {final_angles[joint_index]:.4f} rad")
    print(f"Angle change:  {change[joint_index]:.4f} rad")

env.close()

print("\nTest completed.")
