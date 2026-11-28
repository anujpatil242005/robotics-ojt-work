import pybullet as p
import pybullet_data

p.connect(p.DIRECT)
p.setAdditionalSearchPath(pybullet_data.getDataPath())

robot = p.loadURDF(
    "kuka_iiwa/model.urdf",
    useFixedBase=True
)

info = p.getJointInfo(robot, 6)
state = p.getLinkState(robot, 6, computeForwardKinematics=True)

print("Link name:", info[12].decode("utf-8"))
print("Parent frame position:", info[14])
print("Parent frame orientation:", info[15])
print("World position:", state[4])
print("World orientation:", state[5])

p.disconnect()
