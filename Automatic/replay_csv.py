import csv
import time

import pybullet as p
import pybullet_data

CSV_FILE = "robot_motion.csv"
JOINT_COUNT = 7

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


def move_to_pose(target, steps=180):
    start = [p.getJointState(robot, j)[0] for j in range(JOINT_COUNT)]

    for step in range(steps + 1):
        t = step / steps
        smooth_t = 3 * t**2 - 2 * t**3

        for j in range(JOINT_COUNT):
            angle = start[j] + smooth_t * (target[j] - start[j])
            p.setJointMotorControl2(
                robot,
                j,
                p.POSITION_CONTROL,
                targetPosition=angle,
                force=200,
                maxVelocity=1
            )

        p.stepSimulation()
        time.sleep(1 / 240)


try:
    with open(CSV_FILE, newline="") as csvfile:
        reader = csv.DictReader(csvfile)
        poses = [
            [float(row[f"joint_{j}_radians"]) for j in range(JOINT_COUNT)]
            for row in reader
        ]

    if not poses:
        raise ValueError("The CSV file contains no recorded poses.")

    print(f"Loaded {len(poses)} poses from {CSV_FILE}")

    for pose in poses:
        move_to_pose(pose)

    print("Replay finished. Close the PyBullet window to exit.")
    input("Press Enter in this terminal to close PyBullet...")

finally:
    if p.isConnected():
        p.disconnect()