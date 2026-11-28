import pybullet as p
import pybullet_data
import time

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)

p.loadURDF("plane.urdf")
robot = p.loadURDF(
    "kuka_iiwa/model.urdf",
    basePosition=[0, 0, 0],
    useFixedBase=True
)

joint_count = p.getNumJoints(robot)
joint_angles = [0.0] * joint_count
step = 0.05

print("Joint controls: 1–7 select joint, Left/Right change angle, Esc exits")

selected_joint = 0

while True:
    keys = p.getKeyboardEvents()

    if 27 in keys and keys[27] & p.KEY_WAS_TRIGGERED:
        break

    for key, joint in zip(
        [ord("1"), ord("2"), ord("3"), ord("4"), ord("5"), ord("6"), ord("7")],
        range(7)
    ):
        if key in keys and keys[key] & p.KEY_WAS_TRIGGERED:
            selected_joint = joint
            print(f"Selected joint: {selected_joint + 1}")

    if p.B3G_LEFT_ARROW in keys and keys[p.B3G_LEFT_ARROW] & p.KEY_IS_DOWN:
        joint_angles[selected_joint] += step

    if p.B3G_RIGHT_ARROW in keys and keys[p.B3G_RIGHT_ARROW] & p.KEY_IS_DOWN:
        joint_angles[selected_joint] -= step

    p.setJointMotorControlArray(
        robot,
        range(7),
        p.POSITION_CONTROL,
        targetPositions=joint_angles,
        forces=[200] * 7
    )

    p.stepSimulation()
    time.sleep(1 / 240)

p.disconnect()