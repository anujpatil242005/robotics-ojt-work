import time
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)

p.loadURDF("plane.urdf")
robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]

end_effector = 6
target = [0.4, 0.0, 0.5]
step_size = 0.005

# Red target marker (no external URDF file needed)
visual_shape = p.createVisualShape(
    p.GEOM_SPHERE,
    radius=0.025,
    rgbaColor=[1, 0, 0, 1]
)
target_marker = p.createMultiBody(
    baseMass=0,
    baseVisualShapeIndex=visual_shape,
    basePosition=target
)

print("Click the PyBullet window, then use:")
print("Arrow keys = move X/Y | W/S = move up/down")
print("Close the PyBullet window to stop")

while p.isConnected():
    keys = p.getKeyboardEvents()

    if keys.get(p.B3G_UP_ARROW, 0) & p.KEY_IS_DOWN:
        target[0] += step_size
    if keys.get(p.B3G_DOWN_ARROW, 0) & p.KEY_IS_DOWN:
        target[0] -= step_size
    if keys.get(p.B3G_LEFT_ARROW, 0) & p.KEY_IS_DOWN:
        target[1] += step_size
    if keys.get(p.B3G_RIGHT_ARROW, 0) & p.KEY_IS_DOWN:
        target[1] -= step_size
    if keys.get(ord("w"), 0) & p.KEY_IS_DOWN:
        target[2] += step_size
    if keys.get(ord("s"), 0) & p.KEY_IS_DOWN:
        target[2] -= step_size

    # Keep the target in a safer working area
    target[0] = max(0.2, min(0.7, target[0]))
    target[1] = max(-0.4, min(0.4, target[1]))
    target[2] = max(0.2, min(0.8, target[2]))

    p.resetBasePositionAndOrientation(
        target_marker, target, [0, 0, 0, 1]
    )

    joint_positions = p.calculateInverseKinematics(
        robot, end_effector, target
    )

    for i in range(7):
        p.setJointMotorControl2(
            robot,
            i,
            p.POSITION_CONTROL,
            targetPosition=joint_positions[i],
            force=200
        )

    p.stepSimulation()
    time.sleep(1 / 240)