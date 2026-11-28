import pybullet as p
import pybullet_data
import time

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)

p.loadURDF("plane.urdf")
robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]

# Move the arm to a test pose
for joint_index in range(7):
    p.setJointMotorControl2(
        robot,
        joint_index,
        p.POSITION_CONTROL,
        targetPosition=0.3,
        force=200
    )

for step in range(240):
    p.stepSimulation()

    if step % 60 == 0:
        link_state = p.getLinkState(robot, 6)
        position = link_state[4]
        quaternion = link_state[5]
        euler = p.getEulerFromQuaternion(quaternion)

        print("Position (x, y, z):", [round(v, 3) for v in position])
        print("Orientation (roll, pitch, yaw):", [round(v, 3) for v in euler])
        print()

    time.sleep(1 / 240)

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)