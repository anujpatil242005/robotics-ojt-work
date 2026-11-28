
import numpy as np
import pybullet as p

from kuka_rl_env import KukaReachEnv

env = KukaReachEnv(render_mode="human")

try:
    observation, info = env.reset()

    print("\nKUKA IK ACCURACY TEST")
    print("=====================")

    target = env.target_position.tolist()

    # Get actual joint limits from PyBullet
    lower_limits = []
    upper_limits = []
    joint_ranges = []
    rest_poses = []

    for i in range(7):
        joint_info = p.getJointInfo(env.robot, i)

        lower = joint_info[8]
        upper = joint_info[9]

        lower_limits.append(lower)
        upper_limits.append(upper)
        joint_ranges.append(upper - lower)
        rest_poses.append(0.0)

    # Calculate inverse kinematics with limits
    joint_positions = p.calculateInverseKinematics(
        env.robot,
        env.end_effector_index,
        target,
        lowerLimits=lower_limits,
        upperLimits=upper_limits,
        jointRanges=joint_ranges,
        restPoses=rest_poses,
        maxNumIterations=1000,
        residualThreshold=1e-6
    )

    # Apply calculated joint positions
    for i in range(7):
        p.resetJointState(
            env.robot,
            i,
            joint_positions[i]
        )

    # Read actual end-effector position
    link_state = p.getLinkState(
        env.robot,
        env.end_effector_index
    )

    actual_position = np.array(link_state[4])

    distance = np.linalg.norm(
        actual_position - env.target_position
    )

    print("Target:", np.round(target, 4))
    print("Actual:", np.round(actual_position, 4))
    print("Distance:", round(distance, 5), "m")

    if distance < 0.05:
        print("SUCCESS: Target reached within 5 cm.")
    else:
        print("Target tolerance not achieved.")

    input("\nPress Enter to close...")

finally:
    env.close()
