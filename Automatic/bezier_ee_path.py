import time

import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)

p.loadURDF("plane.urdf")
robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]

end_effector = 6

start = [0.40, -0.10, 0.45]
control = [0.50, 0.00, 0.60]  # Pulls the arc upward
finish = [0.40, 0.10, 0.45]

steps = 240

for step in range(steps + 1):
    t = step / steps
    one_minus_t = 1 - t

    # Quadratic Bézier curve
    target = [
        one_minus_t**2 * start[i]
        + 2 * one_minus_t * t * control[i]
        + t**2 * finish[i]
        for i in range(3)
    ]

    joint_targets = p.calculateInverseKinematics(
        robot, end_effector, target
    )

    for joint_index in range(7):
        p.setJointMotorControl2(
            robot,
            joint_index,
            p.POSITION_CONTROL,
            targetPosition=joint_targets[joint_index],
            force=200
        )

    p.stepSimulation()
    time.sleep(1 / 240)

print("Curved path complete. Close the PyBullet window to exit.")

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)