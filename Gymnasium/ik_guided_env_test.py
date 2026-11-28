
import numpy as np
import pybullet as p

from kuka_rl_env import KukaReachEnv
from complete_reward import joint_limits


env = KukaReachEnv(render_mode="human")

try:
    print("\nKUKA IK-GUIDED GYMNASIUM TEST")
    print("============================")

    # 1. Reset the environment
    observation, info = env.reset()

    target = env.target_position.tolist()

    print("Target position:", target)

    # 2. Read actual joint limits
    lower_limits = [limit[0] for limit in joint_limits]
    upper_limits = [limit[1] for limit in joint_limits]
    joint_ranges = [
        upper - lower
        for lower, upper in joint_limits
    ]

    # 3. Calculate desired joint angles using IK
    desired_angles = p.calculateInverseKinematics(
        env.robot,
        env.end_effector_index,
        target,
        lowerLimits=lower_limits,
        upperLimits=upper_limits,
        jointRanges=joint_ranges,
        restPoses=[0.0] * 7,
        maxNumIterations=1000,
        residualThreshold=1e-6
    )

    desired_angles = np.array(
        desired_angles[:7],
        dtype=np.float32
    )

    print("IK joint solution:")
    print(np.round(desired_angles, 4))

    # 4. Move the arm through Gymnasium actions
    max_iterations = 300
    proportional_gain = 1.5

    for step in range(max_iterations):

        current_angles = np.array([
            p.getJointState(env.robot, i)[0]
            for i in range(7)
        ], dtype=np.float32)

        # Calculate joint angle errors
        error = desired_angles - current_angles

        # Convert errors into normalized velocity actions
        action = np.clip(
            proportional_gain * error
            / env.max_joint_velocity,
            -1.0,
            1.0
        ).astype(np.float32)

        # Execute through Gymnasium
        observation, reward, terminated, truncated, info = (
            env.step(action)
        )

        if step % 10 == 0:
            print(
                f"Step: {step + 1:3d} | "
                f"Distance: {info['distance']:.4f} m | "
                f"Reward: {reward:.3f} | "
                f"Collision: {info['collision']}"
            )

        # Stop if target reached or time limit reached
        if terminated or truncated:
            break

    # 5. Report final result
    final_position = np.array(
        p.getLinkState(
            env.robot,
            env.end_effector_index
        )[4]
    )

    final_distance = np.linalg.norm(
        final_position - env.target_position
    )

    print("\nFINAL RESULTS")
    print("-------------")
    print("Target:", np.round(env.target_position, 4))
    print("Actual:", np.round(final_position, 4))
    print("Final distance:", round(final_distance, 5), "m")
    print("Steps executed:", env.current_step)

    if final_distance < 0.05:
        print("SUCCESS: KUKA reached the target!")
    else:
        print("Target tolerance not achieved.")

finally:
    input("\nPress Enter to close the simulation...")
    env.close()
