import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())

robot_id = p.loadURDF(
    "kuka_iiwa/model.urdf",
    basePosition=[0, 0, 0],
    useFixedBase=True,
)

print("\nKUKA joint limits")
print("-" * 50)

for joint_index in range(p.getNumJoints(robot_id)):
    info = p.getJointInfo(robot_id, joint_index)

    joint_name = info[1].decode("utf-8")
    joint_type = info[2]
    lower_limit = info[8]
    upper_limit = info[9]

    if joint_type == p.JOINT_REVOLUTE:
        print(
            f"{joint_name}: "
            f"{lower_limit:.3f} to {upper_limit:.3f} radians "
            f"({lower_limit * 180 / 3.14159265:.1f}° to "
            f"{upper_limit * 180 / 3.14159265:.1f}°)"
        )

print("\nClose the PyBullet window to finish.")
input("Press Enter in the terminal to exit...")
p.disconnect()