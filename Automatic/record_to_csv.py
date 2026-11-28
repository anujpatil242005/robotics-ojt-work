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

poses = [
    [0.0, 0.3, 0.0, -0.8, 0.0, 0.5, 0.0],
    [0.4, 0.2, 0.0, -1.0, 0.2, 0.6, 0.2],
    [-0.3, 0.4, 0.1, -0.7, -0.2, 0.5, -0.1],
    [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
]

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
    with open(CSV_FILE, "w", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["time_seconds"] + [f"joint_{j}_radians" for j in range(JOINT_COUNT)])

        elapsed = 0.0

        for pose in poses:
            move_to_pose(pose)

            joint_angles = [
                p.getJointState(robot, j)[0]
                for j in range(JOINT_COUNT)
            ]

            writer.writerow([round(elapsed, 3)] + joint_angles)
            elapsed += 180 / 240

    print(f"Saved joint-angle samples to {CSV_FILE}")

    input("Press Enter in this terminal to close PyBullet...")

finally:
    if p.isConnected():
        p.disconnect()