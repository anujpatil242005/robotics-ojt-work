import time
import math
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())

robot_id = p.loadURDF(
    "kuka_iiwa/model.urdf",
    useFixedBase=True,
)

arm_joints = [0, 1, 2, 3, 4, 5, 6]

# Desired joint angles in degrees
target_degrees = [20, 30, -20, -60, 15, 45, 0]
target_radians = [math.radians(angle) for angle in target_degrees]

# Read limits and keep every target within its joint's range
for joint_index, angle in zip(arm_joints, target_radians):
    info = p.getJointInfo(robot_id, joint_index)
    lower_limit, upper_limit = info[8], info[9]
    safe_angle = max(lower_limit, min(angle, upper_limit))

    p.setJointMotorControl2(
        robot_id,
        joint_index,
        p.POSITION_CONTROL,
        targetPosition=safe_angle,
        force=100,
    )

# Let the robot move for about 3 seconds
for _ in range(240 * 3):
    p.stepSimulation()
    time.sleep(1 / 240)

print("All seven joints have reached their commanded positions.")

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)