import random
import pybullet as p
import pybullet_data
import matplotlib.pyplot as plt

p.connect(p.DIRECT)
p.setAdditionalSearchPath(pybullet_data.getDataPath())

robot = p.loadURDF(
    "kuka_iiwa/model.urdf",
    basePosition=[0, 0, 0],
    useFixedBase=True
)

end_effector = 6
points = []

# Sample random joint angles and record the end-effector position.
for _ in range(2500):
    for joint in range(7):
        angle = random.uniform(-2.5, 2.5)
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
ax.set_title("Approximate KUKA iiwa Workspace")

plt.show()