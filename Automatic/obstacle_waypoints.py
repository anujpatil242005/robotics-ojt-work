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

# Obstacle in the arm's workspace
obstacle_collision = p.createCollisionShape(
    p.GEOM_BOX,
    halfExtents=[0.08, 0.08, 0.12]
)
obstacle_visual = p.createVisualShape(
    p.GEOM_BOX,
    halfExtents=[0.08, 0.08, 0.12],
    rgbaColor=[0.9, 0.2, 0.2, 1]
)
obstacle = p.createMultiBody(
    baseMass=0,
    baseCollisionShapeIndex=obstacle_collision,
    baseVisualShapeIndex=obstacle_visual,
    basePosition=[0.45, 0.0, 0.12]
)

end_effector = 6
joint_count = 7
orientation = p.getQuaternionFromEuler([0, 0, 0])

def move_to(position, steps=180):
    joint_targets = p.calculateInverseKinematics(
        robot,
        end_effector,
        position,
        targetOrientation=orientation
    )

    for joint in range(joint_count):
        p.setJointMotorControl2(
            robot,
            joint,
            p.POSITION_CONTROL,
            targetPosition=joint_targets[joint],
            force=200
        )

    for _ in range(steps):
        p.stepSimulation()
        time.sleep(1 / 240)

# Route: approach, rise over the obstacle, then move to the destination
waypoints = [
    [0.30, -0.20, 0.35],
    [0.40, -0.10, 0.55],
    [0.55,  0.00, 0.55],
    [0.60,  0.20, 0.40],
]

try:
    for point in waypoints:
        move_to(point)

    print("Waypoint route finished.")

    while True:
        p.stepSimulation()
        time.sleep(1 / 240)

except KeyboardInterrupt:
    pass

finally:
    p.disconnect()