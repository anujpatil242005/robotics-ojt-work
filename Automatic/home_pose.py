import time
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)
p.loadURDF("plane.urdf")

robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]
joints = list(range(7))

# Neutral/home pose: all arm joints at zero radians
home_angles = [0.0] * 7

for joint, target in zip(joints, home_angles):
    p.setJointMotorControl2(
        bodyUniqueId=robot,
        jointIndex=joint,
        controlMode=p.POSITION_CONTROL,
        targetPosition=target,
        force=200
    )

# Wait until the joints are close to the home angles
tolerance = 0.02
for step in range(240 * 10):
    p.stepSimulation()
    time.sleep(1 / 240)

    actual_angles = [
        p.getJointState(robot, joint)[0]
        for joint in joints
    ]

    if all(
        abs(target - actual) < tolerance
        for target, actual in zip(home_angles, actual_angles)
    ):
        print("Arm reached the home pose.")
        break
else:
    print("Home pose not reached within 10 seconds.")

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)

p.disconnect()