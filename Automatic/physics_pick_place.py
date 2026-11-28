import time
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)

TIME_STEP = 1 / 240
p.setTimeStep(TIME_STEP)

p.loadURDF("plane.urdf")

robot = p.loadURDF(
    "kuka_iiwa/model.urdf",
    basePosition=[0, 0, 0],
    useFixedBase=True
)

END_EFFECTOR = 6

pickup = [0.45, -0.15, 0.20]
dropoff = [0.45, 0.15, 0.20]
safe_height = 0.65

cube = p.loadURDF(
    "cube_small.urdf",
    basePosition=pickup
)


def move_to(target, duration=2.0):
    """Move the arm toward a target using inverse kinematics."""
    joint_targets = p.calculateInverseKinematics(
        robot,
        END_EFFECTOR,
        target
    )

    for joint in range(7):
        p.setJointMotorControl2(
            bodyUniqueId=robot,
            jointIndex=joint,
            controlMode=p.POSITION_CONTROL,
            targetPosition=joint_targets[joint],
            force=200
        )

    for _ in range(int(duration / TIME_STEP)):
        p.stepSimulation()
        time.sleep(TIME_STEP)


def move_to_home(duration=2.0):
    """Return the arm to its zero-angle home pose."""
    home_angles = [0.0] * 7

    for joint in range(7):
        p.setJointMotorControl2(
            robot,
            joint,
            p.POSITION_CONTROL,
            targetPosition=home_angles[joint],
            force=200
        )

    for _ in range(int(duration / TIME_STEP)):
        p.stepSimulation()
        time.sleep(TIME_STEP)


try:
    # Approach the cube from above, then lower to pickup height.
    move_to([pickup[0], pickup[1], safe_height])
    move_to(pickup)

    # Find the cube's position relative to the end-effector.
    link_position, link_orientation = p.getLinkState(
        robot,
        END_EFFECTOR,
        computeForwardKinematics=True
    )[4:6]

    cube_position, cube_orientation = p.getBasePositionAndOrientation(cube)

    inverse_position, inverse_orientation = p.invertTransform(
        link_position,
        link_orientation
    )

    relative_position, relative_orientation = p.multiplyTransforms(
        inverse_position,
        inverse_orientation,
        cube_position,
        cube_orientation
    )

    # Attach the cube to the end-effector.
    constraint = p.createConstraint(
        parentBodyUniqueId=robot,
        parentLinkIndex=END_EFFECTOR,
        childBodyUniqueId=cube,
        childLinkIndex=-1,
        jointType=p.JOINT_FIXED,
        jointAxis=[0, 0, 0],
        parentFramePosition=relative_position,
        childFramePosition=[0, 0, 0],
        parentFrameOrientation=relative_orientation
    )

    print("Cube attached.")

    # Lift, carry, and lower to the drop-off.
    move_to([pickup[0], pickup[1], safe_height])
    move_to([dropoff[0], dropoff[1], safe_height])
    move_to(dropoff)

    # Release and place the cube on the floor.
    p.removeConstraint(constraint)

    p.resetBasePositionAndOrientation(
        cube,
        [dropoff[0], dropoff[1], 0.025],
        [0, 0, 0, 1]
    )
    p.resetBaseVelocity(cube, [0, 0, 0], [0, 0, 0])

    print("Cube released at the drop-off.")

    # Return the arm to its home pose.
    move_to_home()
    print("Arm returned to home position.")

    input("Press Enter to close PyBullet...")

finally:
    p.disconnect()