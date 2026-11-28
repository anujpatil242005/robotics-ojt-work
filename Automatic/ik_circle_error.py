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

center = [0.45, 0.0, 0.55]
radius = 0.10
steps = 240
errors = []

try:
    for step in range(steps):
        angle = 2 * math.pi * step / steps
        target = [
            center[0] + radius * math.cos(angle),
            center[1] + radius * math.sin(angle),
            center[2]
        ]

        solution = p.calculateInverseKinematics(
            robot, end_effector, target
        )

        for joint in range(7):
            p.setJointMotorControl2(
                robot, joint, p.POSITION_CONTROL,
                targetPosition=solution[joint], force=200
            )

        p.stepSimulation()

        actual = p.getLinkState(
            robot, end_effector, computeForwardKinematics=True
        )[4]

        error = math.sqrt(sum(
            (actual[i] - target[i]) ** 2 for i in range(3)
        ))
        errors.append(error)

        p.addUserDebugLine(
            actual, actual,
            lineColorRGB=[1, 0, 0],
            lineWidth=4,
            lifeTime=0
        )

        time.sleep(time_step)

    mean_error = sum(errors) / len(errors)
    max_error = max(errors)

    print(f"Mean position error: {mean_error:.4f} m")
    print(f"Maximum position error: {max_error:.4f} m")

    input("Press Enter to close the simulation...")

finally:
    p.disconnect()