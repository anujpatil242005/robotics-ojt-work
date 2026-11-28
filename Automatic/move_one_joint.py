import time
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())

robot = p.loadURDF(
    "kuka_iiwa/model.urdf",
    useFixedBase=True
)

# Move joint 1 to 0.5 radians; leave the other joints at their current positions.
p.setJointMotorControl2(
    bodyUniqueId=robot,
    jointIndex=0,
    controlMode=p.POSITION_CONTROL,
    targetPosition=0.5,
    force=200
)

for _ in range(240 * 3):
    p.stepSimulation()
    time.sleep(1 / 240)

input("Press Enter to close...")
p.disconnect()