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

# A box obstacle in front of the arm
collision_shape = p.createCollisionShape(
    p.GEOM_BOX,
    halfExtents=[0.08, 0.08, 0.12]
)
obstacle = p.createMultiBody(
    baseMass=0,
    baseCollisionShapeIndex=collision_shape,
    basePosition=[0.45, 0.0, 0.25]
)

# Move the arm toward a target near the obstacle
target = [0.45, 0.0, 0.45]
angles = p.calculateInverseKinematics(robot, 6, target)

p.setJointMotorControlArray(
    robot,
    range(7),
    p.POSITION_CONTROL,
    targetPositions=angles[:7],
    forces=[200] * 7
)

for _ in range(240 * 5):
    p.stepSimulation()
    time.sleep(1 / 240)

p.performCollisionDetection()
contacts = p.getContactPoints(bodyA=robot, bodyB=obstacle)

if contacts:
    print("Collision detected: the arm is touching the obstacle.")
else:
    print("No collision detected in the final pose.")

input("Press Enter to close...")
p.disconnect()