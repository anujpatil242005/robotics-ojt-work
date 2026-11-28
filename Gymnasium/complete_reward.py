
def calculate_joint_penalty(joint_angles, joint_limits, safety_margin=0.2):
    penalty = 0

    for angle, (lower, upper) in zip(joint_angles, joint_limits):
        if angle - lower < safety_margin:
            penalty -= 5
        elif upper - angle < safety_margin:
            penalty -= 5

    return penalty


def calculate_reward(
    old_distance,
    new_distance,
    joint_angles,
    joint_limits,
    success=False
):
    # 1. Reward movement towards the target
    progress_reward = (old_distance - new_distance) * 100

    # 2. Reward reaching the target
    success_reward = 10 if success else 0

    # 3. Penalise joints approaching their limits
    joint_penalty = calculate_joint_penalty(
        joint_angles, joint_limits
    )

    # 4. Small penalty for each simulation step
    time_penalty = -0.01

    total_reward = (
        progress_reward
        + success_reward
        + joint_penalty
        + time_penalty
    )

    print("\nREWARD BREAKDOWN")
    print("Progress reward:", round(progress_reward, 3))
    print("Success reward:", success_reward)
    print("Joint penalty:", joint_penalty)
    print("Time penalty:", time_penalty)
    print("Total reward:", round(total_reward, 3))

    return total_reward



# KUKA arm joint limits (radians)
joint_limits = [
    (-2.967, 2.967),
    (-2.094, 2.094),
    (-2.967, 2.967),
    (-2.094, 2.094),
    (-2.967, 2.967),
    (-2.094, 2.094),
    (-3.054, 3.054)
]


def calculate_joint_penalty(
    joint_angles,
    joint_limits,
    safety_margin=0.2
):
    penalty = 0

    for angle, (lower, upper) in zip(
        joint_angles, joint_limits
    ):
        if angle - lower < safety_margin:
            penalty -= 5
        elif upper - angle < safety_margin:
            penalty -= 5

    return penalty


def calculate_reward(
    old_distance,
    new_distance,
    joint_angles,
    joint_limits,
    success=False,
    collision=False
):
    progress_reward = (old_distance - new_distance) * 100

    success_reward = 10 if success else 0

    joint_penalty = calculate_joint_penalty(
        joint_angles, joint_limits
    )

    collision_penalty = -50 if collision else 0

    time_penalty = -0.01

    total_reward = (
        progress_reward
        + success_reward
        + joint_penalty
        + collision_penalty
        + time_penalty
    )

    return total_reward


if __name__ == "__main__":
    reward = calculate_reward(
        0.50,
        0.45,
        [0, 0, 0, 0, 0, 0, 0],
        joint_limits
    )

    print("Test reward:", reward)

