import time
import math
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())

robot_id = p.loadURDF(
    "kuka_iiwa/model.urdf",
    useFixedBase=True,
)

arm_joints = [0, 1, 2, 3, 4, 5, 6]

# Two poses, in degrees
start_degrees = [0, 0, 0, 0, 0, 0, 0]
end_degrees   = [20, 30, -20, -60, 15, 45, 0]

start_angles = [math.radians(a) for a in start_degrees]
end_angles = [math.radians(a) for a in end_degrees]

# Read each joint's limits and clamp both poses to them
for i, joint_index in enumerate(arm_joints):
    info = p.getJointInfo(robot_id, joint_index)
    lower, upper = info[8], info[9]

    start_angles[i] = max(lower, min(start_angles[i], upper))
    end_angles[i] = max(lower, min(end_angles[i], upper))

# Move gradually from the start pose to the end pose
steps = 240
for step in range(steps + 1):
    fraction = step / steps

    for i, joint_index in enumerate(arm_joints):
        angle = start_angles[i] + fraction * (
            end_angles[i] - start_angles[i]
        )

        p.setJointMotorControl2(
            robot_id,
            joint_index,
            p.POSITION_CONTROL,
            targetPosition=angle,
            force=100,
        )

    p.stepSimulation()
    time.sleep(1 / 240)

print("Interpolation complete.")

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)