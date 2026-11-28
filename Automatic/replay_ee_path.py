import csv
import time

import pybullet as p
import pybullet_data

with open("ee_recording.csv", newline="") as file:
    reader = csv.DictReader(file)
    path = [
        [float(row["x"]), float(row["y"]), float(row["z"])]
        for row in reader
    ]

if not path:
    raise ValueError("ee_recording.csv has no recorded points.")

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)

p.loadURDF("plane.urdf")
robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]

end_effector = 6

marker_shape = p.createVisualShape(
    p.GEOM_SPHERE,
    radius=0.02,
    rgbaColor=[1, 0, 0, 1]
)
marker = p.createMultiBody(
    baseMass=0,
    baseVisualShapeIndex=marker_shape,
    basePosition=path[0]
)

for target in path:
    p.resetBasePositionAndOrientation(marker, target, [0, 0, 0, 1])

    joint_positions = p.calculateInverseKinematics(
        robot, end_effector, target
    )

    for joint_index in range(7):
        p.setJointMotorControl2(
            robot,
            joint_index,
            p.POSITION_CONTROL,
            targetPosition=joint_positions[joint_index],
            force=200
        )

    # Advance several simulation steps for smoother movement
    for _ in range(8):
        p.stepSimulation()
        time.sleep(1 / 240)

print("Replay finished. Close the PyBullet window to exit.")

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)