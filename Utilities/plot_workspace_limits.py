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
joint_info = [p.getJointInfo(robot, j) for j in range(7)]

points = []

for _ in range(2500):
    for joint, info in enumerate(joint_info):
        lower_limit = info[8]
        upper_limit = info[9]

        # Some joints may report invalid limits; use a safe fallback.
        if lower_limit >= upper_limit:
            lower_limit, upper_limit = -2.5, 2.5

        angle = random.uniform(lower_limit, upper_limit)
        p.resetJointState(robot, joint, angle)

    position = p.getLinkState(
        robot,
        end_effector,
        computeForwardKinematics=True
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
ax.set_title("KUKA iiwa Workspace — Joint Limits Applied")

plt.show()