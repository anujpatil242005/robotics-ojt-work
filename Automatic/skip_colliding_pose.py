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

# Box obstacle
shape = p.createCollisionShape(
    p.GEOM_BOX,
    halfExtents=[0.08, 0.08, 0.12]
)
obstacle = p.createMultiBody(
    baseMass=0,
    baseCollisionShapeIndex=shape,
    basePosition=[0.45, 0.0, 0.25]
)

# Save the arm's current joint positions
current_angles = [
    p.getJointState(robot, j)[0]
    for j in range(7)
]

# Test a proposed target pose
target = [0.45, 0.0, 0.45]
proposed_angles = p.calculateInverseKinematics(robot, 6, target)

# Temporarily place the arm in the proposed pose
for j in range(7):
    p.resetJointState(robot, j, proposed_angles[j])

p.performCollisionDetection()
contacts = p.getContactPoints(bodyA=robot, bodyB=obstacle)

# Restore the original pose before deciding what to do
for j in range(7):
    p.resetJointState(robot, j, current_angles[j])

if contacts:
    print("Proposed pose collides; keeping the arm in its current pose.")
else:
    print("Proposed pose is clear; moving the arm.")
    p.setJointMotorControlArray(
        robot,
        range(7),
        p.POSITION_CONTROL,
        targetPositions=proposed_angles[:7],
        forces=[200] * 7
    )

for _ in range(240 * 5):
    p.stepSimulation()
    time.sleep(1 / 240)

input("Press Enter to close...")
p.disconnect()