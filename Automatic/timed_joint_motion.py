import time

import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)

p.loadURDF("plane.urdf")
robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]

# Keep the other six arm joints at zero
for joint_index in range(1, 7):
    p.setJointMotorControl2(
        robot,
        joint_index,
        p.POSITION_CONTROL,
        targetPosition=0,
        force=200
    )

# Rotate joint 0 for two seconds
p.setJointMotorControl2(
    robot,
    0,
    p.VELOCITY_CONTROL,
    targetVelocity=0.5,
    force=100
)

for _ in range(480):  # 480 steps at 240 steps/second = 2 seconds
    p.stepSimulation()
    time.sleep(1 / 240)

# Stop joint 0
p.setJointMotorControl2(
    robot,
    0,
    p.VELOCITY_CONTROL,
    targetVelocity=0,
    force=100
)

print("Joint 0 stopped. Close the PyBullet window to exit.")

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)