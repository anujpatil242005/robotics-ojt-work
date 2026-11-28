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
time_step = 1 / 240
p.setTimeStep(time_step)

# Four corners of a square in front of the robot
corners = [
    [0.45, -0.15, 0.50],
    [0.45,  0.15, 0.50],
    [0.45,  0.15, 0.70],
    [0.45, -0.15, 0.70],
]

def move_to(target, duration=2.0):
    solution = p.calculateInverseKinematics(
        robot, end_effector, target
    )

    for i in range(7):
        p.setJointMotorControl2(
            robot,
            i,
            p.POSITION_CONTROL,
            targetPosition=solution[i],
            force=200
        )

    for _ in range(int(duration / time_step)):
        p.stepSimulation()

        position = p.getLinkState(
            robot, end_effector, computeForwardKinematics=True
        )[4]

        p.addUserDebugLine(
            position,
            position,
            lineColorRGB=[1, 0, 0],
            lineWidth=4,
            lifeTime=0
        )
        time.sleep(time_step)

try:
    while p.isConnected():
        for corner in corners:
            move_to(corner)
except KeyboardInterrupt:
    pass
finally:
    p.disconnect()