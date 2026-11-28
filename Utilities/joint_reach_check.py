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

tolerance = 0.02  # radians
max_steps = 240 * 10

for step in range(max_steps):
    p.stepSimulation()
    time.sleep(1 / 240)

    current_angles = [
        p.getJointState(robot, joint)[0]
        for joint in joints
    ]

    errors = [
        abs(target - current)
        for target, current in zip(target_angles, current_angles)
    ]

    if all(error < tolerance for error in errors):
        print(f"Reached target after {step / 240:.2f} seconds.")
        break
else:
    print("Target was not reached within 10 seconds.")

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)

p.disconnect()