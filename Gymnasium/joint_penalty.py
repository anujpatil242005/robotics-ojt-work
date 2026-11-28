
def calculate_joint_penalty(joint_angles, joint_limits, safety_margin=0.2):
    penalty = 0

    for angle, (lower, upper) in zip(joint_angles, joint_limits):

        distance_to_lower = angle - lower
        distance_to_upper = upper - angle

        if distance_to_lower < safety_margin:
            penalty -= 5

        elif distance_to_upper < safety_margin:
            penalty -= 5

    return penalty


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

# Example joint positions
joint_angles = [0, 0, 2.85, 0, 0, 0, 0]

penalty = calculate_joint_penalty(joint_angles, joint_limits)

print("Joint angles:", joint_angles)
print("Joint-limit penalty:", penalty)
