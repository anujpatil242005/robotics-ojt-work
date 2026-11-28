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
move_step = 0.01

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

print("W/S: X | A/D: Y | R/F: Z")
print("Close the PyBullet window to stop.")

try:
    while p.isConnected():
        keys = p.getKeyboardEvents()

        controls = [
            ("w", 0, 1), ("s", 0, -1),
            ("a", 1, 1), ("d", 1, -1),
            ("r", 2, 1), ("f", 2, -1)
        ]

        for key, axis, direction in controls:
            code = ord(key)
            if code in keys and keys[code] & p.KEY_IS_DOWN:
                target[axis] += direction * move_step

        target[0] = max(0.15, min(target[0], 0.70))
        target[1] = max(-0.45, min(target[1], 0.45))
        target[2] = max(0.10, min(target[2], 0.85))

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

        link_state = p.getLinkState(
            robot, end_effector, computeForwardKinematics=True
        )
        actual_position = link_state[4]

        p.addUserDebugText(
            f"Target: {target[0]:.2f}, {target[1]:.2f}, {target[2]:.2f}",
            [0, 0, 1.0],
            textColorRGB=[1, 0, 0],
            textSize=1.3,
            lifeTime=0.1
        )
        p.addUserDebugText(
            f"End effector: {actual_position[0]:.2f}, "
            f"{actual_position[1]:.2f}, {actual_position[2]:.2f}",
            [0, 0, 0.9],
            textColorRGB=[0, 0, 1],
            textSize=1.3,
            lifeTime=0.1
        )

        time.sleep(1 / 240)

finally:
    if p.isConnected():
        p.disconnect()