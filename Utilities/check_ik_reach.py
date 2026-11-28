import time
import math

import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)

p.loadURDF("plane.urdf")
robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]

end_effector = 6

targets = [
    [0.40, 0.00, 0.50],
    [0.50, 0.10, 0.45],
    [0.30, -0.20, 0.60],
    [0.90, 0.00, 0.80],  # likely beyond the arm's reach
]

for target in targets:
    joint_targets = p.calculateInverseKinematics(
        robot,
        end_effector,
        target
    )

    for joint_index in range(7):
        p.setJointMotorControl2(
            robot,
            joint_index,
            p.POSITION_CONTROL,
            targetPosition=joint_targets[joint_index],
            force=200
        )

    # Let the arm approach the target
    for _ in range(480):
        p.stepSimulation()
        time.sleep(1 / 240)

    actual_position = p.getLinkState(robot, end_effector)[4]

    error = math.dist(target, actual_position)

    print(f"Target: {target}")
    print(f"Actual: {[round(v, 3) for v in actual_position]}")
    print(f"Position error: {error:.3f} m")

    if error < 0.03:
        print("Result: reached closely")
    else:
        print("Result: target not reached closely")
    print()

print("Test complete. Close the PyBullet window to exit.")

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)