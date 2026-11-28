import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())

robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]

print("Joint | Name | Type | Lower limit | Upper limit")
print("-" * 70)

for joint in range(p.getNumJoints(robot)):
    info = p.getJointInfo(robot, joint)

    name = info[1].decode("utf-8")
    joint_type = info[2]
    lower_limit = info[8]
    upper_limit = info[9]

    if joint_type == p.JOINT_REVOLUTE:
        type_name = "Revolute"
    elif joint_type == p.JOINT_PRISMATIC:
        type_name = "Prismatic"
    else:
        type_name = str(joint_type)

    print(
        f"{joint:>5} | {name:<20} | {type_name:<10} | "
        f"{lower_limit:>11.3f} | {upper_limit:>11.3f}"
    )

input("\nPress Enter to close...")
p.disconnect()