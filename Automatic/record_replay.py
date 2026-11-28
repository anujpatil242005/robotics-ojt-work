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

joint_count = 7
recorded_poses = []

# Two poses to record
poses = [
    [0.0, 0.3, 0.0, -0.8, 0.0, 0.5, 0.0],
    [0.4, 0.2, 0.0, -1.0, 0.2, 0.6, 0.2],
    [-0.3, 0.4, 0.1, -0.7, -0.2, 0.5, -0.1],
    [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
]

def move_to_pose(target, steps=180):
    start = [p.getJointState(robot, j)[0] for j in range(joint_count)]

    for step in range(steps + 1):
        t = step / steps
        smooth_t = 3 * t**2 - 2 * t**3

        for j in range(joint_count):
            angle = start[j] + smooth_t * (target[j] - start[j])
            p.setJointMotorControl2(
                robot, j, p.POSITION_CONTROL,
                targetPosition=angle,
                force=200,
                maxVelocity=1
            )

        p.stepSimulation()
        time.sleep(1 / 240)

try:
    print("Recording poses...")
    for pose in poses:
        move_to_pose(pose)
        recorded_poses.append(
            [p.getJointState(robot, j)[0] for j in range(joint_count)]
        )

    print("Recorded", len(recorded_poses), "poses.")
    print("Replaying recorded motion...")

    for pose in recorded_poses:
        move_to_pose(pose)

    print("Replay complete. Close the PyBullet window to exit.")

    while p.isConnected():
        p.stepSimulation()
        time.sleep(1 / 240)

finally:
    if p.isConnected():
        p.disconnect()