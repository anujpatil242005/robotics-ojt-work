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

# Obstacle
half_extents = [0.12, 0.12, 0.18]
collision_shape = p.createCollisionShape(
    p.GEOM_BOX,
    halfExtents=half_extents
)
visual_shape = p.createVisualShape(
    p.GEOM_BOX,
    halfExtents=half_extents,
    rgbaColor=[0.9, 0.2, 0.2, 1]
)
obstacle = p.createMultiBody(
    baseMass=0,
    baseCollisionShapeIndex=collision_shape,
    baseVisualShapeIndex=visual_shape,
    basePosition=[0.48, 0.0, 0.18]
)

end_effector = 6
joint_count = 7

waypoints = [
    [0.35, -0.25, 0.45],
    [0.35, -0.25, 0.65],
    [0.65,  0.25, 0.65],
    [0.65,  0.25, 0.45]
]

orientation = p.getQuaternionFromEuler([0, 0, 0])


def move_to(position, steps=240):
    joint_angles = p.calculateInverseKinematics(
        robot,
        end_effector,
        position,
        targetOrientation=orientation
    )

    for joint_index in range(joint_count):
        p.setJointMotorControl2(
            robot,
            joint_index,
            p.POSITION_CONTROL,
            targetPosition=joint_angles[joint_index],
            force=200,
            maxVelocity=0.7
        )

    for _ in range(steps):
        p.stepSimulation()
        time.sleep(1 / 240)

        contacts = p.getContactPoints(bodyA=robot, bodyB=obstacle)

        if contacts:
            print("Collision detected! Stopping the motion.")
            return False

    return True


print("Moving through waypoints with collision checks.")

try:
    for point in waypoints:
        if not move_to(point):
            break

    print("Motion finished. Close the PyBullet window to exit.")

    while p.isConnected():
        p.stepSimulation()
        time.sleep(1 / 240)

finally:
    if p.isConnected():
        p.disconnect()