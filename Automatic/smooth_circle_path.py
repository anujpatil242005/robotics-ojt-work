import csv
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
steps = 480
rows = []

try:
    for step in range(steps + 1):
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
                robot,
                joint,
                p.POSITION_CONTROL,
                targetPosition=solution[joint],
                force=200
            )

        p.stepSimulation()

        actual = p.getLinkState(
            robot,
            end_effector,
            computeForwardKinematics=True
        )[4]

        error = math.sqrt(sum(
            (actual[i] - target[i]) ** 2 for i in range(3)
        ))

        rows.append([
            step * time_step,
            *target,
            *actual,
            error
        ])

        p.addUserDebugLine(
            actual,
            actual,
            lineColorRGB=[1, 0, 0],
            lineWidth=4,
            lifeTime=0
        )

        time.sleep(time_step)

    with open("smooth_circle_data.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "time_s",
            "target_x", "target_y", "target_z",
            "actual_x", "actual_y", "actual_z",
            "error_m"
        ])
        writer.writerows(rows)

    print("Saved motion data to smooth_circle_data.csv")
    input("Press Enter to close the simulation...")

finally:
    p.disconnect()