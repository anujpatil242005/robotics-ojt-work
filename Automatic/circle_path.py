import math
import time

import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)
p.setTimeStep(1 / 240)

p.loadURDF("plane.urdf")
robot = p.loadURDF(
    "kuka_iiwa/model.urdf",
    basePosition=[0, 0, 0],
    useFixedBase=True
)

end_effector = 6
joint_count = 7

# Smaller, reachable circle in front of the robot
center_x, center_y, center_z = 0.45, 0.0, 0.45
radius = 0.08

steps = 360
target_orientation = p.getQuaternionFromEuler([0, 0, 0])

# Draw the complete planned circle first
for i in range(steps):
    a1 = 2 * math.pi * i / steps
    a2 = 2 * math.pi * (i + 1) / steps

    p1 = [
        center_x + radius * math.cos(a1),
        center_y + radius * math.sin(a1),
        center_z
    ]
    p2 = [
        center_x + radius * math.cos(a2),
        center_y + radius * math.sin(a2),
        center_z
    ]

    p.addUserDebugLine(
        p1, p2,
        lineColorRGB=[0, 0, 1],
        lineWidth=2,
        lifeTime=0
    )

print("Blue circle = complete planned path. Robot is now following it.")

try:
    for i in range(steps + 1):
        angle = 2 * math.pi * i / steps

        target_position = [
            center_x + radius * math.cos(angle),
            center_y + radius * math.sin(angle),
            center_z
        ]

        joint_angles = p.calculateInverseKinematics(
            robot,
            end_effector,
            target_position,
            targetOrientation=target_orientation
        )

        for j in range(joint_count):
            p.setJointMotorControl2(
                robot,
                j,
                p.POSITION_CONTROL,
                targetPosition=joint_angles[j],
                force=200
            )

        # Let the arm track each point
        for _ in range(8):
            p.stepSimulation()
            time.sleep(1 / 240)

finally:
    p.disconnect()