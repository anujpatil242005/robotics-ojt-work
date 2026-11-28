import time
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)

p.loadURDF("plane.urdf")
robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]
p.resetBasePositionAndOrientation(robot, [0, 0, 0], [0, 0, 0, 1])

left_finger = 8
right_finger = 11

for _ in range(240):
    p.stepSimulation()
    time.sleep(1 / 240)

while p.isConnected():
    # Open
    p.setJointMotorControl2(
        robot, left_finger, p.POSITION_CONTROL,
        targetPosition=0.8, force=20
    )
    p.setJointMotorControl2(
        robot, right_finger, p.POSITION_CONTROL,
        targetPosition=-0.8, force=20
    )

    for _ in range(720):
        p.stepSimulation()
        time.sleep(1 / 240)

    # Close
    p.setJointMotorControl2(
        robot, left_finger, p.POSITION_CONTROL,
        targetPosition=0.0, force=20
    )
    p.setJointMotorControl2(
        robot, right_finger, p.POSITION_CONTROL,
        targetPosition=0.0, force=20
    )

    for _ in range(720):
        p.stepSimulation()
        time.sleep(1 / 240)