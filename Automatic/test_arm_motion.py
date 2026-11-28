import time
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)

p.loadURDF("plane.urdf")
robot = p.loadURDF(
    "kuka_iiwa/model.urdf",
    basePosition=[0, 0, 0],
    useFixedBase=True
)

print("Robot loaded. Moving joint 1 back and forth.")

try:
    while p.isConnected():
        # Move joint 1 to one position.
        p.setJointMotorControl2(
            robot, 1, p.POSITION_CONTROL,
            targetPosition=0.7, force=200
        )
        for _ in range(240):
            if not p.isConnected():
                break
            p.stepSimulation()
            time.sleep(1 / 240)

        # Move joint 1 back to the other position.
        p.setJointMotorControl2(
            robot, 1, p.POSITION_CONTROL,
            targetPosition=-0.7, force=200
        )
        for _ in range(240):
            if not p.isConnected():
                break
            p.stepSimulation()
            time.sleep(1 / 240)

finally:
    if p.isConnected():
        p.disconnect()