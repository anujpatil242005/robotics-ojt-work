import random
import pybullet as p
import pybullet_data
import matplotlib.pyplot as plt

p.connect(p.DIRECT)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]
end_effector = 6

points = []

for _ in range(1500):
    # Random joint angles within the robot's reported limits
    for joint in range(7):
        info = p.getJointInfo(robot, joint)
        lower, upper = info[8], info[9]

        if lower >= upper:  # Some joints may not report usable limits
            lower, upper = -3.14, 3.14

        angle = random.uniform(lower, upper)
        p.resetJointState(robot, joint, angle)

    position = p.getLinkState(
        robot, end_effector, computeForwardKinematics=True
    )[4]
    points.append(position)

p.disconnect()

xs = [point[0] for point in points]
ys = [point[1] for point in points]
zs = [point[2] for point in points]

fig = plt.figure()
ax = fig.add_subplot(111, projection="3d")
ax.scatter(xs, ys, zs, s=2)
ax.set_xlabel("X (m)")
ax.set_ylabel("Y (m)")
ax.set_zlabel("Z (m)")
ax.set_title("Sampled KUKA End-Effector Workspace")
plt.show()