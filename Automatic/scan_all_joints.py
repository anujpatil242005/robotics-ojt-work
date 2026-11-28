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

angles_to_test = [-0.8, 0.0, 0.8]

try:
    for joint in range(7):
        print(f"\nTesting joint {joint}")

        for angle in angles_to_test:
            p.resetJointState(robot, joint, angle)
            p.performCollisionDetection()

            contacts = p.getContactPoints(bodyA=robot, bodyB=obstacle)
            result = "CONTACT" if contacts else "clear"
            print(f"  {angle:+.1f} rad: {result}")

            time.sleep(0.3)

    print("\nScan complete. Close the PyBullet window to exit.")
    while p.isConnected():
        p.stepSimulation()
        time.sleep(1 / 240)

finally:
    if p.isConnected():
        p.disconnect()