import pybullet as p
import pybullet_data

p.connect(p.DIRECT)
p.setAdditionalSearchPath(pybullet_data.getDataPath())

robot = p.loadURDF(
    "kuka_iiwa/model.urdf",
    useFixedBase=True
)

print("Joint count:", p.getNumJoints(robot))

for joint in range(p.getNumJoints(robot)):
    info = p.getJointInfo(robot, joint)
    print(
        f"Joint {joint}: {info[1].decode('utf-8')} | "
        f"type={info[2]} | child link={info[12].decode('utf-8')}"
    )

p.disconnect()