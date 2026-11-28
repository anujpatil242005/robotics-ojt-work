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

# Small box to pick up
box_shape = p.createCollisionShape(
    p.GEOM_BOX,
    halfExtents=[0.035, 0.035, 0.035]
)
box_visual = p.createVisualShape(
    p.GEOM_BOX,
    halfExtents=[0.035, 0.035, 0.035],
    rgbaColor=[0.2, 0.6, 1, 1]
)
box = p.createMultiBody(
    baseMass=0.1,
    baseCollisionShapeIndex=box_shape,
    baseVisualShapeIndex=box_visual,
    basePosition=[0.45, 0.0, 0.04]
)

end_effector = 6

def move_to(target, seconds=2):
    angles = p.calculateInverseKinematics(robot, end_effector, target)
    p.setJointMotorControlArray(
        robot,
        range(7),
        p.POSITION_CONTROL,
        targetPositions=angles[:7],
        forces=[200] * 7
    )

    for _ in range(int(240 * seconds)):
        p.stepSimulation()
        time.sleep(1 / 240)

# Move above the box, then lower toward it
move_to([0.45, 0.0, 0.25])
move_to([0.45, 0.0, 0.10])

# Attach the box to the end effector with a fixed constraint
constraint = p.createConstraint(
    parentBodyUniqueId=robot,
    parentLinkIndex=end_effector,
    childBodyUniqueId=box,
    childLinkIndex=-1,
    jointType=p.JOINT_FIXED,
    jointAxis=[0, 0, 0],
    parentFramePosition=[0, 0, 0],
    childFramePosition=[0, 0, 0]
)

# Lift and move to the drop location
move_to([0.45, 0.0, 0.30])
move_to([0.30, 0.20, 0.30])

# Release the box
p.removeConstraint(constraint)
move_to([0.30, 0.20, 0.45])

input("Press Enter to close...")
p.disconnect()