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
waypoints = [
    [0.45,  0.00, 0.55],
    [0.45,  0.20, 0.55],
    [0.45, -0.20, 0.55],
    [0.55,  0.00, 0.65],
    [0.45,  0.00, 0.55]
]

steps_per_segment = 120
paused = False
restart = False

marker_shape = p.createVisualShape(
    p.GEOM_SPHERE, radius=0.025, rgbaColor=[1, 0, 0, 1]
)
marker = p.createMultiBody(
    baseMass=0,
    baseVisualShapeIndex=marker_shape,
    basePosition=waypoints[0]
)

print("Space: pause/resume | R: restart | Close window: quit")

try:
    while p.isConnected():
        for start, end in zip(waypoints, waypoints[1:]):
            for step in range(steps_per_segment + 1):
                if not p.isConnected():
                    break

                keys = p.getKeyboardEvents()

                if ord(" ") in keys and keys[ord(" ")] & p.KEY_WAS_TRIGGERED:
                    paused = not paused

                if ord("r") in keys and keys[ord("r")] & p.KEY_WAS_TRIGGERED:
                    restart = True
                    break

                while paused and p.isConnected():
                    keys = p.getKeyboardEvents()

                    if ord(" ") in keys and keys[ord(" ")] & p.KEY_WAS_TRIGGERED:
                        paused = False
                    if ord("r") in keys and keys[ord("r")] & p.KEY_WAS_TRIGGERED:
                        restart = True
                        paused = False
                        break

                    p.stepSimulation()
                    time.sleep(1 / 240)

                if restart or not p.isConnected():
                    break

                fraction = step / steps_per_segment
                target = [
                    start[i] + fraction * (end[i] - start[i])
                    for i in range(3)
                ]

                p.resetBasePositionAndOrientation(
                    marker, target, [0, 0, 0, 1]
                )

                joint_angles = p.calculateInverseKinematics(
                    robot, end_effector, target
                )

                for joint in range(7):
                    p.setJointMotorControl2(
                        robot,
                        joint,
                        p.POSITION_CONTROL,
                        targetPosition=joint_angles[joint],
                        force=200
                    )

                p.stepSimulation()
                time.sleep(1 / 240)

            if restart or not p.isConnected():
                break

        if not restart:
            break

        restart = False
        p.resetBasePositionAndOrientation(
            marker, waypoints[0], [0, 0, 0, 1]
        )

finally:
    if p.isConnected():
        p.disconnect()