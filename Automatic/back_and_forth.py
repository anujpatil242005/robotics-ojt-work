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

pose_a = [0.0, -0.5, 0.0, 1.2, 0.0, -0.7, 0.0]
pose_b = [0.5, -0.8, 0.3, 0.8, -0.3, -0.5, 0.2]

time_step = 1 / 240
p.setTimeStep(time_step)

def move_to_pose(target, duration=2.0):
    start = [p.getJointState(robot, i)[0] for i in range(7)]
    steps = int(duration / time_step)

    for step in range(steps + 1):
        fraction = step / steps

        for i in range(7):
            angle = start[i] + fraction * (target[i] - start[i])
            p.setJointMotorControl2(
                robot,
                i,
                p.POSITION_CONTROL,
                targetPosition=angle,
                force=200
            )

        p.stepSimulation()
        time.sleep(time_step)

try:
    while True:
        move_to_pose(pose_a)
        move_to_pose(pose_b)
except KeyboardInterrupt:
    pass
finally:
    p.disconnect()