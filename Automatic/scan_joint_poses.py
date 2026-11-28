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

joint = 1
test_angles = [-1.0, -0.5, 0.0, 0.5, 1.0]

try:
    for angle in test_angles:
        # Set a test pose, then update collision detection.
        p.resetJointState(robot, joint, angle)
        p.performCollisionDetection()

        contacts = p.getContactPoints(bodyA=robot, bodyB=obstacle)

        if contacts:
            print(f"{angle:+.1f} rad: CONTACT")
        else:
            print(f"{angle:+.1f} rad: clear")

        time.sleep(0.5)

    print("Pose scan complete. Close the PyBullet window to exit.")

    while p.isConnected():
        p.stepSimulation()
        time.sleep(1 / 240)

finally:
    if p.isConnected():
        p.disconnect()