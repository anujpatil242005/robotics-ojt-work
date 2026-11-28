import time
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)
p.loadURDF("plane.urdf")

robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]
joints = list(range(7))

# Target joint angles in radians
target_angles = [0.3, -0.4, 0.2, -1.0, 0.1, 0.6, 0.0]

# Send the target pose once
for joint, angle in zip(joints, target_angles):
    p.setJointMotorControl2(
        bodyUniqueId=robot,
        jointIndex=joint,
        controlMode=p.POSITION_CONTROL,
        targetPosition=angle,
        force=200
    )

# Simulate for 3 seconds so the arm can reach the pose
for _ in range(3 * 240):
    p.stepSimulation()
    time.sleep(1 / 240)

# Print the final joint angles
for joint in joints:
    angle = p.getJointState(robot, joint)[0]
    print(f"Joint {joint}: {angle:.3f} rad")

# Keep the window open; the arm should hold its target pose
while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)

p.disconnect()