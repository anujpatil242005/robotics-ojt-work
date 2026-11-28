import math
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

center_x, center_y, center_z = 0.45, 0.0, 0.55
radius = 0.10
steps_per_circle = 240

try:
    while p.isConnected():
        for step in range(steps_per_circle):
            angle = 2 * math.pi * step / steps_per_circle

            target = [
                center_x + radius * math.cos(angle),
                center_y + radius * math.sin(angle),
                center_z
            ]

            solution = p.calculateInverseKinematics(
                robot, end_effector, target
            )

            for joint in range(7):
                p.setJointMotorControl2(
                    robot,
                    joint,
                    p.POSITION_CONTROL,
                    targetPosition=solution[joint],
                    force=200
                )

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

except KeyboardInterrupt:
    pass
finally:
    p.disconnect()