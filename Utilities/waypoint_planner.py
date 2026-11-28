import math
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
half = [0.12, 0.12, 0.18]
collision = p.createCollisionShape(p.GEOM_BOX, halfExtents=half)
visual = p.createVisualShape(
    p.GEOM_BOX,
    halfExtents=half,
    rgbaColor=[0.9, 0.2, 0.2, 1]
)
obstacle = p.createMultiBody(
    baseMass=0,
    baseCollisionShapeIndex=collision,
    baseVisualShapeIndex=visual,
    basePosition=[0.48, 0.0, 0.18]
)

start = [0.35, -0.25, 0.45]
goal = [0.65, 0.25, 0.45]

# Candidate routes: go around the obstacle at different heights
candidates = [
    [start, [0.35, -0.25, 0.65], [0.65, 0.25, 0.65], goal],
    [start, [0.35, -0.25, 0.80], [0.65, 0.25, 0.80], goal],
]

def distance(a, b):
    return math.sqrt(sum((a[i] - b[i]) ** 2 for i in range(3)))

def route_length(route):
    return sum(distance(route[i], route[i + 1]) for i in range(len(route) - 1))

# Choose the candidate with the shorter total distance
best_route = min(candidates, key=route_length)

print("Selected route:")
for point in best_route:
    print(point)

# Draw the chosen route
for i in range(len(best_route) - 1):
    p.addUserDebugLine(
        best_route[i],
        best_route[i + 1],
        lineColorRGB=[0, 0, 1],
        lineWidth=3,
        lifeTime=0
    )

end_effector = 6
orientation = p.getQuaternionFromEuler([0, 0, 0])

def move_to(position, steps=240):
    angles = p.calculateInverseKinematics(
        robot,
        end_effector,
        position
    )

    for j in range(7):
        p.setJointMotorControl2(
            robot,
            j,
            p.POSITION_CONTROL,
            targetPosition=angles[j],
            force=200,
            maxVelocity=0.6
        )

    for _ in range(steps):
        p.stepSimulation()
        time.sleep(1 / 240)

try:
    for point in best_route:
        move_to(point)

    print("Route complete. Close the PyBullet window to exit.")

    while p.isConnected():
        p.stepSimulation()
        time.sleep(1 / 240)

finally:
    if p.isConnected():
        p.disconnect()