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
step = 0.01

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

print("Move target: W/S = X, A/D = Y, R/F = Z")
print("Close the PyBullet window to stop.")

try:
    while p.isConnected():
        keys = p.getKeyboardEvents()

        if ord("w") in keys and keys[ord("w")] & p.KEY_IS_DOWN:
            target[0] += step
        if ord("s") in keys and keys[ord("s")] & p.KEY_IS_DOWN:
            target[0] -= step
        if ord("a") in keys and keys[ord("a")] & p.KEY_IS_DOWN:
            target[1] += step
        if ord("d") in keys and keys[ord("d")] & p.KEY_IS_DOWN:
            target[1] -= step
        if ord("r") in keys and keys[ord("r")] & p.KEY_IS_DOWN:
            target[2] += step
        if ord("f") in keys and keys[ord("f")] & p.KEY_IS_DOWN:
            target[2] -= step

        # Keep the target above the floor and within a reasonable range.
        target[2] = max(0.10, min(target[2], 0.85))
        target[0] = max(0.15, min(target[0], 0.70))
        target[1] = max(-0.45, min(target[1], 0.45))

        p.resetBasePositionAndOrientation(
            marker, target, [0, 0, 0, 1]
        )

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
        time.sleep(1 / 240)

finally:
    if p.isConnected():
        p.disconnect()