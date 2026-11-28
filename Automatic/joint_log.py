import csv
import time
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)
p.loadURDF("plane.urdf")

robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]
joints = list(range(7))
target_angles = [0.3, -0.4, 0.2, -1.0, 0.1, 0.6, 0.0]

for joint, target in zip(joints, target_angles):
    p.setJointMotorControl2(
        robot,
        joint,
        p.POSITION_CONTROL,
        targetPosition=target,
        force=200
    )

with open("joint_log.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["time_s"] + [f"joint_{j}_rad" for j in joints])

    for step in range(240 * 5):
        p.stepSimulation()

        elapsed = step / 240
        angles = [p.getJointState(robot, joint)[0] for joint in joints]
        writer.writerow([f"{elapsed:.3f}"] + [f"{angle:.5f}" for angle in angles])

        time.sleep(1 / 240)

print("Saved joint data to joint_log.csv")

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)

p.disconnect()