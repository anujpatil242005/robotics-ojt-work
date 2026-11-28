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

target = [0.45, 0.0, 0.55]
marker_shape = p.createVisualShape(
    p.GEOM_SPHERE, radius=0.025, rgbaColor=[1, 0, 0, 1]
)
marker = p.createMultiBody(
    baseMass=0,
    baseVisualShapeIndex=marker_shape,
    basePosition=target
)

print("Moving toward the target. Close the PyBullet window to stop.")

try:
    joint_targets = p.calculateInverseKinematics(
        robot, end_effector, target
    )

    for joint in range(7):
        p.setJointMotorControl2(
            robot,
            joint,
            p.POSITION_CONTROL,
            targetPosition=joint_targets[joint],
            force=200
        )

    while p.isConnected():
        p.stepSimulation()

        contacts = p.getContactPoints(bodyA=robot, bodyB=obstacle)
        if contacts:
            print("Obstacle contact detected; stopping the arm.")
            for joint in range(7):
                p.setJointMotorControl2(
                    robot,
                    joint,
                    p.VELOCITY_CONTROL,
                    targetVelocity=0,
                    force=200
                )
            break

        time.sleep(1 / 240)

    while p.isConnected():
        p.stepSimulation()
        time.sleep(1 / 240)

finally:
    if p.isConnected():
        p.disconnect()