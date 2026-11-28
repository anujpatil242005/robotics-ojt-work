import pybullet as p
import pybullet_data

p.connect(p.DIRECT)
p.setAdditionalSearchPath(pybullet_data.getDataPath())

robot = p.loadURDF(
    "kuka_iiwa/model.urdf",
    useFixedBase=True
)

for joint in range(p.getNumJoints(robot)):
    info = p.getJointInfo(robot, joint)

    name = info[1].decode("utf-8")
    joint_type = info[2]
    lower_limit = info[8]
    upper_limit = info[9]

    print(f"Joint {joint}: {name}")
    print(f"  Type: {joint_type}")
    print(f"  Limits: {lower_limit:.3f} to {upper_limit:.3f} radians")

p.disconnect()