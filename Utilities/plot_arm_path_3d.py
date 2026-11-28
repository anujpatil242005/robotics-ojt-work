import pybullet as p
import pybullet_data
import matplotlib.pyplot as plt

p.connect(p.DIRECT)
p.setAdditionalSearchPath(pybullet_data.getDataPath())

robot = p.loadURDF(
    "kuka_iiwa/model.urdf",
    useFixedBase=True
)

end_effector = 6
start = [0.35, -0.15, 0.45]
finish = [0.35, 0.15, 0.45]
steps = 50

target_path = []
actual_path = []

for i in range(steps + 1):
    t = i / steps
    target = [
        start[a] + t * (finish[a] - start[a])
        for a in range(3)
    ]
    target_path.append(target)

    angles = p.calculateInverseKinematics(robot, end_effector, target)

    for joint in range(7):
        p.resetJointState(robot, joint, angles[joint])

    actual = p.getLinkState(
        robot,
        end_effector,
        computeForwardKinematics=True
    )[4]
    actual_path.append(actual)

p.disconnect()

fig = plt.figure()
ax = fig.add_subplot(111, projection="3d")

ax.plot(
    [p[0] for p in target_path],
    [p[1] for p in target_path],
    [p[2] for p in target_path],
    label="Target path"
)

ax.plot(
    [p[0] for p in actual_path],
    [p[1] for p in actual_path],
    [p[2] for p in actual_path],
    "--",
    label="IK result"
)

ax.set_xlabel("X (m)")
ax.set_ylabel("Y (m)")
ax.set_zlabel("Z (m)")
ax.set_title("KUKA iiwa End-Effector Path")
ax.legend()
plt.show()