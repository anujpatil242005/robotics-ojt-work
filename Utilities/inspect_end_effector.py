import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())

robot = p.loadURDF(
    "kuka_iiwa/model.urdf",
    useFixedBase=True
)

p.stepSimulation()

state = p.getLinkState(
    robot,
    6,
    computeForwardKinematics=True
)

print("End-effector position:", state[4])
print("End-effector orientation (quaternion):", state[5])

input("Press Enter to close...")
p.disconnect()