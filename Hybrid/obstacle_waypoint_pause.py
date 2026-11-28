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
collision = p.createCollisionShape(p.GEOM_BOX, halfExtents=half_extents)
visual = p.createVisualShape(
    p.GEOM_BOX,
    halfExtents=half_extents,
    rgbaColor=[0.9, 0.2, 0.2, 1]
)
p.createMultiBody(
    baseMass=0,
    baseCollisionShapeIndex=collision,
    baseVisualShapeIndex=visual,
    basePosition=[0.48, 0.0, 0.18]
)

end_effector = 6
joint_count = 7
orientation = p.getQuaternionFromEuler([0, 0, 0])

waypoints = [
    [0.35, -0.25, 0.45],
    [0.35, -0.25, 0.65],
    [0.65,  0.25, 0.65],
    [0.65,  0.25, 0.45]
]

paused = False
stop_requested = False


def handle_keys():
    global paused, stop_requested

    keys = p.getKeyboardEvents()

    if p.B3G_SPACE in keys and keys[p.B3G_SPACE] & p.KEY_WAS_TRIGGERED:
        paused = not paused
        print("Paused" if paused else "Resumed")

    if 27 in keys and keys[27] & p.KEY_WAS_TRIGGERED:
        stop_requested = True


def step_with_controls():
    while paused and not stop_requested:
        handle_keys()
        p.stepSimulation()
        time.sleep(1 / 240)

    if not stop_requested:
        handle_keys()
        p.stepSimulation()
        time.sleep(1 / 240)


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
        step_with_controls()
        if stop_requested:
            return


print("Space = pause/resume | Esc = stop")

try:
    for point in waypoints:
        move_to(point)
        if stop_requested:
            break

    print("Motion finished or stopped. Close the PyBullet window to exit.")

    while p.isConnected():
        handle_keys()
        p.stepSimulation()
        time.sleep(1 / 240)

finally:
    if p.isConnected():
        p.disconnect()