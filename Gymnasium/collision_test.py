
import pybullet as p
import pybullet_data

# Start PyBullet
physics_client = p.connect(p.DIRECT)
p.setAdditionalSearchPath(pybullet_data.getDataPath())

p.setGravity(0, 0, -9.81)

# Load floor and KUKA robot
plane = p.loadURDF("plane.urdf")

robot = p.loadSDF(
    "kuka_iiwa/kuka_with_gripper.sdf"
)[0]

# Reset the seven arm joints
for i in range(7):
    p.resetJointState(robot, i, 0.0)

# Get the current end-effector position
link_state = p.getLinkState(robot, 6)
ee_position = link_state[4]

# Create a small obstacle at the end-effector position
obstacle_shape = p.createCollisionShape(
    p.GEOM_BOX,
    halfExtents=[0.05, 0.05, 0.05]
)

obstacle = p.createMultiBody(
    baseMass=0,
    baseCollisionShapeIndex=obstacle_shape,
    basePosition=ee_position
)

# Update collision detection
p.performCollisionDetection()

# Check distance between robot and obstacle
contacts = p.getClosestPoints(
    bodyA=robot,
    bodyB=obstacle,
    distance=0.0
)

print("\nKUKA COLLISION TEST")
print("-------------------")

if contacts:
    print("COLLISION DETECTED!")

    for contact in contacts:
        print("Robot link index:", contact[3])
        print("Obstacle link index:", contact[4])
        print("Contact distance:", contact[8])

else:
    print("No collision detected.")

p.disconnect()
