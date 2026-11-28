import time
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]

print("Joint | Name | Angle (rad) | Velocity (rad/s)")
print("-" * 60)

for joint in range(p.getNumJoints(robot)):
    info = p.getJointInfo(robot, joint)
    name = info[1].decode("utf-8")

    # This model includes fixed joints; skip those.
    if info[2] == p.JOINT_FIXED:
        continue

    angle, velocity = p.getJointState(robot, joint)[:2]
    print(f"{joint:>5} | {name:<20} | {angle:>11.3f} | {velocity:>15.3f}")

input("\nPress Enter to close...")
p.disconnect()