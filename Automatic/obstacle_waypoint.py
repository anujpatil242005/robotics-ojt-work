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

# Obstacle in the robot's path
obstacle_collision = p.createCollisionShape(
    p.GEOM_BOX,
    halfExtents=[0.12, 0.12, 0.18]
)
obstacle_visual = p.createVisualShape(
    p.GEOM_BOX,
    halfExtents=[0.12, 0.12, 0.18],
    rgbaColor=[0.9, 0.2, 0.2, 1]
)
p.createMultiBody(
    baseMass=0,
    baseCollisionShapeIndex=obstacle_collision,
    baseVisualShapeIndex=obstacle_visual,
    basePosition=[0.48, 0.0, 0.18]
)

end_effector = 6
joint_count = 7
orientation = p.getQuaternionFromEuler([0, 0, 0])

# Move above the obstacle, then across it, then down to the target
waypoints = [
    [0.35, -0.25, 0.45],
    [0.35, -0.25, 0.65],
    [0.65,  0.25, 0.65],
    [0.65,  0.25, 0.45]
]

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

try:
    for point in waypoints:
        move_to(point)

    print("Waypoint motion finished. Close the PyBullet window to exit.")

    while p.isConnected():
        p.stepSimulation()
        time.sleep(1 / 240)

finally:
    if p.isConnected():
        p.disconnect()