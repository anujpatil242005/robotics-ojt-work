import csv
import time

import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)

p.loadURDF("plane.urdf")
robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]

end_effector = 6
target = [0.4, 0.0, 0.5]

joint_positions = p.calculateInverseKinematics(
    robot,
    end_effector,
    target
)

for i in range(7):
    p.setJointMotorControl2(
        robot,
        i,
        p.POSITION_CONTROL,
        targetPosition=joint_positions[i],
        force=200
    )

rows = []

# Let the arm move and record its actual position
for step in range(1200):
    p.stepSimulation()

    if step % 12 == 0:
        link_state = p.getLinkState(robot, end_effector)
        x, y, z = link_state[4]
        rows.append([step / 240, x, y, z])

    time.sleep(1 / 240)

with open("ee_recording.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["time_seconds", "x", "y", "z"])
    writer.writerows(rows)

print(f"Saved {len(rows)} samples to ee_recording.csv")

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)