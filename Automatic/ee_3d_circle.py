import math
import time

import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)

p.loadURDF("plane.urdf")
robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]

end_effector = 6

center_x = 0.42
center_y = 0.0
base_z = 0.48
radius = 0.06
height_variation = 0.04
steps = 360

for step in range(steps + 1):
    angle = 2 * math.pi * step / steps

    target = [
        center_x + radius * math.cos(angle),
        center_y + radius * math.sin(angle),
        base_z + height_variation * math.sin(angle)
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

print("3D circular path complete.")

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)