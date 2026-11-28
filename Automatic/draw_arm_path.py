import time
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
corners = [
    [0.35, -0.15, 0.45],
    [0.35,  0.15, 0.45],
    [0.50,  0.15, 0.45],
    [0.50, -0.15, 0.45],
    [0.35, -0.15, 0.45],
]

trail = []

for start, finish in zip(corners, corners[1:]):
    for step in range(101):
        t = step / 100
        target = [
            start[i] + t * (finish[i] - start[i])
            for i in range(3)
        ]

        angles = p.calculateInverseKinematics(
            robot, end_effector, target
        )

        p.setJointMotorControlArray(
            robot,
            range(7),
            p.POSITION_CONTROL,
            targetPositions=angles[:7],
            forces=[200] * 7
        )

        for _ in range(8):
            p.stepSimulation()
            time.sleep(1 / 240)

        actual = p.getLinkState(
            robot, end_effector, computeForwardKinematics=True
        )[4]
        trail.append(actual)

        if len(trail) > 1:
            p.addUserDebugLine(
                trail[-2], trail[-1],
                lineColorRGB=[1, 0, 0],
                lineWidth=2,
                lifeTime=0
            )

input("Press Enter to close the simulation...")
p.disconnect()