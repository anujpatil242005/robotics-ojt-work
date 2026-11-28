
from complete_reward import calculate_reward, joint_limits

safe_joints = [0, 0, 0, 0, 0, 0, 0]

near_limit_joints = [0, 0, 2.85, 0, 0, 0, 0]


def test_scenario(name, old_distance, new_distance,
                  joint_angles, success=False):

    reward = calculate_reward(
        old_distance,
        new_distance,
        joint_angles,
        joint_limits,
        success
    )

    print(f"{name}: {reward:.3f}")
    print("-" * 40)


print("\nKUKA REWARD FUNCTION TESTS\n")

# Scenario 1: Arm moves closer
test_scenario(
    "Moving closer",
    0.50, 0.45,
    safe_joints
)

# Scenario 2: Arm moves farther away
test_scenario(
    "Moving farther",
    0.50, 0.55,
    safe_joints
)

# Scenario 3: Arm reaches the target
test_scenario(
    "Target reached",
    0.10, 0.04,
    safe_joints,
    success=True
)

# Scenario 4: Arm approaches a joint limit
test_scenario(
    "Joint near limit",
    0.50, 0.45,
    near_limit_joints
)
