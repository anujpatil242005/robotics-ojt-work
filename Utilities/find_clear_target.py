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

box_collision = p.createCollisionShape(
    p.GEOM_BOX, halfExtents=[0.12, 0.12, 0.12]
)
box_visual = p.createVisualShape(
    p.GEOM_BOX,
    halfExtents=[0.12, 0.12, 0.12],
    rgbaColor=[0.9, 0.2, 0.2, 1]
)
obstacle = p.createMultiBody(
    baseMass=0,
    baseCollisionShapeIndex=box_collision,
    baseVisualShapeIndex=box_visual,
    basePosition=[0.45, 0, 0.12]
)

candidates = [
    [0.35,  0.30, 0.55],
    [0.35, -0.30, 0.55],
    [0.60,  0.30, 0.65],
    [0.60, -0.30, 0.65],
    [0.30,  0.00, 0.75],
]

chosen_target = None

try:
    for target in candidates:
        joint_angles = p.calculateInverseKinematics(
            robot, end_effector, target
        )

        # Set the candidate pose directly for this basic contact test.
        for joint in range(7):
            p.resetJointState(robot, joint, joint_angles[joint])

        p.performCollisionDetection()
        contacts = p.getContactPoints(bodyA=robot, bodyB=obstacle)

        if not contacts:
            chosen_target = target
            print("Found a candidate with no detected box contact:", target)
            break

        print("Candidate has box contact; trying another:", target)

    if chosen_target is not None:
        # Command the arm toward the selected target.
        joint_angles = p.calculateInverseKinematics(
            robot, end_effector, chosen_target
        )
        for joint in range(7):
            p.setJointMotorControl2(
                robot,
                joint,
                p.POSITION_CONTROL,
                targetPosition=joint_angles[joint],
                force=200
            )

        while p.isConnected():
            p.stepSimulation()
            time.sleep(1 / 240)
    else:
        print("No clear candidate found in this small list.")
        while p.isConnected():
            p.stepSimulation()
            time.sleep(1 / 240)

finally:
    if p.isConnected():
        p.disconnect()