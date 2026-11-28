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
targets = [
    [0.45, 0.0, 0.55],
    [0.35, 0.25, 0.45],
]

time_step = 1 / 240
p.setTimeStep(time_step)

def move_to(target, duration=2):
    solution = p.calculateInverseKinematics(
        robot, end_effector, target
    )
    for i in range(7):
        p.setJointMotorControl2(
            robot, i, p.POSITION_CONTROL,
            targetPosition=solution[i], force=200
        )

    for _ in range(int(duration / time_step)):
        p.stepSimulation()
        position = p.getLinkState(
            robot, end_effector, computeForwardKinematics=True
        )[4]
        p.addUserDebugLine(
            position, position,
            lineColorRGB=[1, 0, 0],
            lineWidth=5,
            lifeTime=0
        )
        time.sleep(time_step)

try:
    while p.isConnected():
        for target in targets:
            move_to(target)
except KeyboardInterrupt:
    pass
finally:
    p.disconnect()