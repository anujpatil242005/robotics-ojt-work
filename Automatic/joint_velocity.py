import time
import pybullet as p
import pybullet_data

physics_client = p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)

p.loadURDF("plane.urdf")
robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]

joint_indices = list(range(7))

# Move joints at these speeds (radians per second)
target_velocities = [0.4, -0.3, 0.3, 0.0, 0.2, 0.0, -0.2]

# Run the velocity command for 2 seconds
duration = 2.0
steps = int(duration * 240)

for _ in range(steps):
    for joint, velocity in zip(joint_indices, target_velocities):
        p.setJointMotorControl2(
            bodyUniqueId=robot,
            jointIndex=joint,
            controlMode=p.VELOCITY_CONTROL,
            targetVelocity=velocity,
            force=100
        )

    p.stepSimulation()
    time.sleep(1 / 240)

# Stop all seven joints
for joint in joint_indices:
    p.setJointMotorControl2(
        bodyUniqueId=robot,
        jointIndex=joint,
        controlMode=p.VELOCITY_CONTROL,
        targetVelocity=0,
        force=100
    )

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)

p.disconnect()