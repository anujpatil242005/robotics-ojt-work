import time
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)

p.loadURDF("plane.urdf")
robot = p.loadURDF(
    "kuka_iiwa/model.urdf",
    basePosition=[0, 0, 0],
    useFixedBase=True
)

box_collision = p.createCollisionShape(
    p.GEOM_BOX,
    halfExtents=[0.12, 0.12, 0.12]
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

# Test one candidate position for joint 1.
joint = 1
candidate_angle = 0.6

# Temporarily set the joint to the candidate angle.
p.resetJointState(robot, joint, candidate_angle)
p.performCollisionDetection()

contacts = p.getContactPoints(bodyA=robot, bodyB=obstacle)

if contacts:
    print("Candidate position is in contact with the obstacle.")
    print("Skipping the move.")
else:
    print("No obstacle contact detected at this candidate position.")
    p.setJointMotorControl2(
        robot,
        joint,
        p.POSITION_CONTROL,
        targetPosition=candidate_angle,
        force=100
    )

    for _ in range(240 * 3):
        if not p.isConnected():
            break
        p.stepSimulation()
        time.sleep(1 / 240)

print("Test finished. Close the PyBullet window to exit.")

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)

if p.isConnected():
    p.disconnect()