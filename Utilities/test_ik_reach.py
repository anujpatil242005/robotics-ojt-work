import pybullet as p
import pybullet_data

p.connect(p.DIRECT)
p.setAdditionalSearchPath(pybullet_data.getDataPath())

robot = p.loadURDF(
    "kuka_iiwa/model.urdf",
    basePosition=[0, 0, 0],
    useFixedBase=True
)

end_effector = 6

targets = [
    [0.40,  0.00, 0.50],
    [0.50,  0.20, 0.60],
    [0.30, -0.25, 0.70],
    [0.70,  0.00, 0.30],
    [0.80,  0.00, 0.80],
]

for target in targets:
    joint_angles = p.calculateInverseKinematics(
        robot, end_effector, target
    )

    for joint in range(7):
        p.resetJointState(robot, joint, joint_angles[joint])

    p.performCollisionDetection()
    actual = p.getLinkState(
        robot, end_effector, computeForwardKinematics=True
    )[4]

    error = sum(
        (actual[i] - target[i]) ** 2 for i in range(3)
    ) ** 0.5

    print(
        f"Target {target} | "
        f"Actual {[round(v, 3) for v in actual]} | "
        f"Error {error:.3f} m"
    )

p.disconnect()