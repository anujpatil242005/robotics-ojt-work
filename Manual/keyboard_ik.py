import time
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)
p.setTimeStep(1 / 240)

p.loadURDF("plane.urdf")
robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]

end_effector = 6
target = [0.3, 0.0, 0.5]
step_size = 0.01

print("Arrow keys: move X/Y | Page Up/Down: move Z | Esc: quit")

while p.isConnected():
    keys = p.getKeyboardEvents()

    if ord("q") in keys and keys[ord("q")] & p.KEY_WAS_TRIGGERED:
        break

    if p.B3G_UP_ARROW in keys and keys[p.B3G_UP_ARROW] & p.KEY_IS_DOWN:
        target[1] += step_size
    if p.B3G_DOWN_ARROW in keys and keys[p.B3G_DOWN_ARROW] & p.KEY_IS_DOWN:
        target[1] -= step_size
    if p.B3G_RIGHT_ARROW in keys and keys[p.B3G_RIGHT_ARROW] & p.KEY_IS_DOWN:
        target[0] += step_size
    if p.B3G_LEFT_ARROW in keys and keys[p.B3G_LEFT_ARROW] & p.KEY_IS_DOWN:
        target[0] -= step_size
    if p.B3G_PAGE_UP in keys and keys[p.B3G_PAGE_UP] & p.KEY_IS_DOWN:
        target[2] += step_size
    if p.B3G_PAGE_DOWN in keys and keys[p.B3G_PAGE_DOWN] & p.KEY_IS_DOWN:
        target[2] -= step_size

    joint_angles = p.calculateInverseKinematics(
        robot, end_effector, target
    )

    for joint, angle in enumerate(joint_angles[:7]):
        p.setJointMotorControl2(
            robot,
            joint,
            p.POSITION_CONTROL,
            targetPosition=angle,
            force=200,
        )

    p.stepSimulation()
    time.sleep(1 / 240)

p.disconnect()