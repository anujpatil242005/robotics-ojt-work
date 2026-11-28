import time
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

    joint_angles = p.calculateInverseKinematics(
        robot, end_effector, target
    )

    for joint in range(7):
        p.resetJointState(robot, joint, joint_angles[joint])

    actual = p.getLinkState(
        robot, end_effector, computeForwardKinematics=True
    )[4]
    actual_path.append(actual)

p.disconnect()

target_x = [point[0] for point in target_path]
target_y = [point[1] for point in target_path]
actual_x = [point[0] for point in actual_path]
actual_y = [point[1] for point in actual_path]

plt.plot(target_x, target_y, label="Target path")
plt.plot(actual_x, actual_y, "--", label="IK result")
plt.xlabel("X (m)")
plt.ylabel("Y (m)")
plt.title("KUKA iiwa: Target vs. IK Path (XY view)")
plt.legend()
plt.axis("equal")
plt.grid(True)
plt.show()