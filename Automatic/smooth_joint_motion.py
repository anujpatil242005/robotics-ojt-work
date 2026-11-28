import time
import pybullet as p
import pybullet_data

# Start PyBullet
physics_client = p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)
p.loadURDF("plane.urdf")

# Load the KUKA iiwa robot
robot = p.loadURDF(
    "kuka_iiwa/model.urdf",
    basePosition=[0, 0, 0],
    useFixedBase=True
)

# Seven target joint angles, in radians
target_angles = [
    0.0, -0.5, 0.0, 1.2, 0.0, -0.7, 0.0
]

# Read the starting joint angles
start_angles = [
    p.getJointState(robot, i)[0]
    for i in range(7)
]

duration = 3.0
steps = 240
time_step = 1.0 / 240.0

p.setTimeStep(time_step)

# Interpolate from start to target
for step in range(steps + 1):
    fraction = step / steps

    for joint_index in range(7):
        angle = (
            start_angles[joint_index]
            + fraction * (
                target_angles[joint_index] - start_angles[joint_index]
            )
        )

        p.setJointMotorControl2(
            bodyUniqueId=robot,
            jointIndex=joint_index,
            controlMode=p.POSITION_CONTROL,
            targetPosition=angle,
            force=200
        )

    p.stepSimulation()
    time.sleep(time_step)

print("Motion complete. Close the PyBullet window to exit.")

while p.isConnected():
    p.stepSimulation()
    time.sleep(time_step)

p.disconnect()