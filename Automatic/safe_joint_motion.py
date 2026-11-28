import time
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())

robot_id = p.loadURDF(
    "kuka_iiwa/model.urdf",
    basePosition=[0, 0, 0],
    useFixedBase=True,
)

# Joint 0 is the first revolute joint
joint_index = 0

# Read this joint's allowed range from the URDF
info = p.getJointInfo(robot_id, joint_index)
lower_limit = info[8]
upper_limit = info[9]

print("Joint:", info[1].decode("utf-8"))
print(f"Allowed range: {lower_limit:.2f} to {upper_limit:.2f} radians")

# Choose a small target angle: 20 degrees, converted to radians
target_angle = 20 * 3.14159265 / 180

# Keep the target inside the joint's allowed range
target_angle = max(lower_limit, min(target_angle, upper_limit))
print(f"Commanded target: {target_angle:.2f} radians")

p.setJointMotorControl2(
    robot_id,
    joint_index,
    p.POSITION_CONTROL,
    targetPosition=target_angle,
    force=100,
)

# Simulate the movement for about 3 seconds
for _ in range(240 * 3):
    p.stepSimulation()
    time.sleep(1 / 240)

print("Joint movement finished. Close the PyBullet window to exit.")

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)