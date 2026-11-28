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

# Move one joint gradually while checking for contact.
joint = 1
positions = [0.0, 0.3, 0.6, 0.9, 1.2]

print("Moving joint. Watch the terminal for contact messages.")

try:
    for target in positions:
        p.setJointMotorControl2(
            robot,
            joint,
            p.POSITION_CONTROL,
            targetPosition=target,
            force=100
        )

        for _ in range(240):
            if not p.isConnected():
                break

            p.stepSimulation()
            contacts = p.getContactPoints(bodyA=robot, bodyB=obstacle)

            if contacts:
                print("Robot touched the obstacle.")
                break

            time.sleep(1 / 240)

        if not p.isConnected() or contacts:
            break

    while p.isConnected():
        p.stepSimulation()
        time.sleep(1 / 240)

finally:
    if p.isConnected():
        p.disconnect()