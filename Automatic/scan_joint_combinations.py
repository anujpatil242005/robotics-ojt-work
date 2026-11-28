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

# Each row contains target angles for joints 0 through 6, in radians.
test_poses = [
    [0, 0, 0, 0, 0, 0, 0],
    [0.3, 0.2, 0, 0.4, 0, 0.2, 0],
    [-0.3, -0.2, 0, -0.4, 0, -0.2, 0],
]

try:
    for pose_number, pose in enumerate(test_poses, start=1):
        for joint, angle in enumerate(pose):
            p.resetJointState(robot, joint, angle)

        p.performCollisionDetection()
        contacts = p.getContactPoints(bodyA=robot, bodyB=obstacle)

        result = "CONTACT" if contacts else "clear"
        print(f"Pose {pose_number}: {result}")

        time.sleep(0.5)

    print("Scan complete. Close the PyBullet window to exit.")
    while p.isConnected():
        p.stepSimulation()
        time.sleep(1 / 240)

finally:
    if p.isConnected():
        p.disconnect()