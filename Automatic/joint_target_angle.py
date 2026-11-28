import time
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)

p.loadURDF("plane.urdf")
robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]

# Hold joints 1–6 at zero
for joint_index in range(1, 7):
    p.setJointMotorControl2(
        robot,
        joint_index,
        p.POSITION_CONTROL,
        targetPosition=0,
        force=200
    )

# Move joint 0 to 45 degrees (PyBullet uses radians)
target_angle = 0.7854

p.setJointMotorControl2(
    robot,
    0,
    p.POSITION_CONTROL,
    targetPosition=target_angle,
    force=200
)

print("Joint 0 moving to 45 degrees.")

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)