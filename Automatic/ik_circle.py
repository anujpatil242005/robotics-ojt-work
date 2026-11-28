import math
import time
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)
p.loadURDF("plane.urdf")

robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]
end_effector_link = 6
joints = list(range(7))

center_x = 0.5
center_y = 0.0
center_z = 0.5
radius = 0.1
steps = 240

for step in range(steps + 1):
    angle = 2 * math.pi * step / steps

    target = [
        center_x + radius * math.cos(angle),
        center_y + radius * math.sin(angle),
        center_z
    ]

    joint_angles = p.calculateInverseKinematics(
        robot, end_effector_link, target
    )

    for joint, joint_angle in zip(joints, joint_angles):
        p.setJointMotorControl2(
            robot,
            joint,
            p.POSITION_CONTROL,
            targetPosition=joint_angle,
            force=200
        )

    p.stepSimulation()
    time.sleep(1 / 240)

print("Circle path complete.")

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)

p.disconnect()