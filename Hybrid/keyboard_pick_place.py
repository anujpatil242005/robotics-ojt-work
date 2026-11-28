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
joint_count = 7

cube_start = [0.55, 0.0, 0.03]
cube = p.loadURDF("cube_small.urdf", basePosition=cube_start, globalScaling=0.7)

target_orientation = p.getQuaternionFromEuler([0, 0, 0])
cube_x, cube_y = cube_start[0], cube_start[1]


def move_to(position, steps=180):
    joint_angles = p.calculateInverseKinematics(
        robot,
        end_effector,
        position,
        targetOrientation=target_orientation
    )

    for joint_index in range(joint_count):
        p.setJointMotorControl2(
            robot,
            joint_index,
            p.POSITION_CONTROL,
            targetPosition=joint_angles[joint_index],
            force=200,
            maxVelocity=1
        )

    for _ in range(steps):
        p.stepSimulation()
        time.sleep(1 / 240)


def pick_and_place():
    global cube

    move_to([cube_x, cube_y, 0.25])
    move_to([cube_x, cube_y, 0.08])

    constraint = p.createConstraint(
        parentBodyUniqueId=robot,
        parentLinkIndex=end_effector,
        childBodyUniqueId=cube,
        childLinkIndex=-1,
        jointType=p.JOINT_FIXED,
        jointAxis=[0, 0, 0],
        parentFramePosition=[0, 0, 0],
        childFramePosition=[0, 0, 0]
    )

    move_to([cube_x, cube_y, 0.30])
    move_to([0.35, 0.25, 0.30])
    move_to([0.35, 0.25, 0.08])

    p.removeConstraint(constraint)
    move_to([0.35, 0.25, 0.30])


print("Arrow keys move the cube. Press P to pick and place. Press ESC to exit.")
print("Move the cube before starting the routine.")

try:
    while p.isConnected():
        keys = p.getKeyboardEvents()

        if p.B3G_LEFT_ARROW in keys and keys[p.B3G_LEFT_ARROW] & p.KEY_WAS_TRIGGERED:
            cube_x -= 0.02
        if p.B3G_RIGHT_ARROW in keys and keys[p.B3G_RIGHT_ARROW] & p.KEY_WAS_TRIGGERED:
            cube_x += 0.02
        if p.B3G_UP_ARROW in keys and keys[p.B3G_UP_ARROW] & p.KEY_WAS_TRIGGERED:
            cube_y += 0.02
        if p.B3G_DOWN_ARROW in keys and keys[p.B3G_DOWN_ARROW] & p.KEY_WAS_TRIGGERED:
            cube_y -= 0.02

        p.resetBasePositionAndOrientation(cube, [cube_x, cube_y, cube_start[2]], [0, 0, 0, 1])

        if ord("p") in keys and keys[ord("p")] & p.KEY_WAS_TRIGGERED:
            pick_and_place()

        if 27 in keys and keys[27] & p.KEY_WAS_TRIGGERED:
            break

        p.stepSimulation()
        time.sleep(1 / 240)

finally:
    if p.isConnected():
        p.disconnect()