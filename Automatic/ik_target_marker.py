import time
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)
p.setTimeStep(1 / 240)

p.loadURDF("plane.urdf")

robot = p.loadURDF(
    "kuka_iiwa/model.urdf",
    basePosition=[0, 0, 0],
    useFixedBase=True
)

end_effector = 6
target = [0.45, 0.0, 0.55]

# Create a small red marker at the target position
marker_shape = p.createVisualShape(
    p.GEOM_SPHERE,
    radius=0.025,
    rgbaColor=[1, 0, 0, 1]
)
marker = p.createMultiBody(
    baseMass=0,
    baseVisualShapeIndex=marker_shape,
    basePosition=target
)

time_step = 1 / 240

try:
    solution = p.calculateInverseKinematics(
        robot,
        end_effector,
        target
    )

    for joint in range(7):
        p.setJointMotorControl2(
            robot,
            joint,
            p.POSITION_CONTROL,
            targetPosition=solution[joint],
            force=200
        )

    while p.isConnected():
        p.stepSimulation()
        time.sleep(time_step)

except KeyboardInterrupt:
    pass
finally:
    p.disconnect()