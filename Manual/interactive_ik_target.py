import time
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)

p.loadURDF("plane.urdf")
robot = p.loadURDF(
    "kuka_iiwa/model.urdf",
    useFixedBase=True
)

end_effector = 6
target = [0.4, 0.0, 0.45]

p.addUserDebugPoints(
    [target],
    [[1, 0, 0]],
    pointSize=10,
    lifeTime=0
)

print("Click in the PyBullet window, then use:")
print("  W / S: move target forward / backward")
print("  A / D: move target left / right")
print("  R / F: move target up / down")
print("  Esc: exit")

while True:
    keys = p.getKeyboardEvents()

    if 27 in keys and keys[27] & p.KEY_WAS_TRIGGERED:
        break

    step = 0.005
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

    angles = p.calculateInverseKinematics(
        robot, end_effector, target
    )

    p.setJointMotorControlArray(
        robot,
        range(7),
        p.POSITION_CONTROL,
        targetPositions=angles[:7],
        forces=[200] * 7
    )

    p.stepSimulation()
    time.sleep(1 / 240)

p.disconnect()