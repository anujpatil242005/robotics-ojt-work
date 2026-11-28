import time
import math
import csv
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)
p.setTimeStep(1 / 240)

p.loadURDF("plane.urdf")
robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]

end_effector = 6

center_x = 0.35
center_y = 0.0
center_z = 0.55
radius = 0.10

with open("ee_path.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([
        "target_x", "target_y", "target_z",
        "actual_x", "actual_y", "actual_z"
    ])

    while p.isConnected():
        for step in range(240):
            angle = 2 * math.pi * step / 240
            target_position = [
                center_x + radius * math.cos(angle),
                center_y,
                center_z + radius * math.sin(angle),
            ]

            joint_angles = p.calculateInverseKinematics(
                robot, end_effector, target_position
            )

            for joint, target_angle in enumerate(joint_angles[:7]):
                p.setJointMotorControl2(
                    robot,
                    joint,
                    p.POSITION_CONTROL,
                    targetPosition=target_angle,
                    force=200,
                )

            p.stepSimulation()

            actual_position = p.getLinkState(
                robot,
                end_effector,
                computeForwardKinematics=True,
            )[4]

            writer.writerow([
                *target_position,
                *actual_position,
            ])

            time.sleep(1 / 240)