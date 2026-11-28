import time
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)

p.loadURDF("plane.urdf")
robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]

# Hold the other joints still, then rotate joint 0 at a constant speed.
for joint_index in range(1, 7):
    p.setJointMotorControl2(
        robot,
        joint_index,
        p.POSITION_CONTROL,
        targetPosition=0,
        force=200
    )

p.setJointMotorControl2(
    robot,
    0,
    p.VELOCITY_CONTROL,
    targetVelocity=0.5,  # radians per second
    force=100
)

print("Joint 0 rotating. Close the PyBullet window to stop.")

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)