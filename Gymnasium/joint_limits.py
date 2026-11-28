
import pybullet as p
import pybullet_data

physics_client = p.connect(p.DIRECT)
p.setAdditionalSearchPath(pybullet_data.getDataPath())

robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]

print("\nKUKA JOINT LIMITS\n")

for joint_index in range(p.getNumJoints(robot)):
    info = p.getJointInfo(robot, joint_index)

    joint_name = info[1].decode("utf-8")
    joint_type = info[2]
    lower_limit = info[8]
    upper_limit = info[9]

    if joint_type == p.JOINT_REVOLUTE:
        print(f"Joint: {joint_name}")
        print(f"  Index: {joint_index}")
        print(f"  Lower limit: {lower_limit:.3f} rad")
        print(f"  Upper limit: {upper_limit:.3f} rad")
        print()

p.disconnect()