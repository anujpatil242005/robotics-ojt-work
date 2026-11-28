import csv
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

# Move to a different reachable pose
target = [0.45, 0.15, 0.45]
joint_targets = p.calculateInverseKinematics(robot, end_effector, target)

for i in range(7):
    p.setJointMotorControl2(
        robot,
        i,
        p.POSITION_CONTROL,
        targetPosition=joint_targets[i],
        force=200
    )

rows = []

for step in range(1200):
    p.stepSimulation()

    if step % 12 == 0:
        joint_angles = [
            p.getJointState(robot, i)[0]
            for i in range(7)
        ]
        x, y, z = p.getLinkState(robot, end_effector)[4]

        rows.append([step / 240, *joint_angles, x, y, z])

    time.sleep(1 / 240)

with open("joint_and_ee_motion.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([
        "time_seconds",
        "joint_0", "joint_1", "joint_2", "joint_3",
        "joint_4", "joint_5", "joint_6",
        "ee_x", "ee_y", "ee_z"
    ])
    writer.writerows(rows)

print(f"Saved {len(rows)} samples to joint_and_ee_motion.csv")

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)