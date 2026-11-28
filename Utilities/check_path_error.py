import time
import math
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)

p.loadURDF("plane.urdf")
robot = p.loadURDF(
    "kuka_iiwa/model.urdf",
    basePosition=[0, 0, 0],
    useFixedBase=True
)

end_effector = 6
start = [0.35, -0.15, 0.45]
finish = [0.35, 0.15, 0.45]
steps = 50

for i in range(steps + 1):
    t = i / steps
    target = [
        start[a] + t * (finish[a] - start[a])
        for a in range(3)
    ]

    joint_angles = p.calculateInverseKinematics(
        robot, end_effector, target
    )

    p.setJointMotorControlArray(
        robot,
        range(7),
        p.POSITION_CONTROL,
        targetPositions=joint_angles[:7],
        forces=[200] * 7
    )

    for _ in range(12):
        p.stepSimulation()
        time.sleep(1 / 240)

    actual = p.getLinkState(
        robot, end_effector, computeForwardKinematics=True
    )[4]

    error = math.dist(target, actual)
    print(f"Target: {target} | Actual: {actual} | Error: {error:.4f} m")

input("Press Enter to close...")
p.disconnect()