import time

import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)

p.loadURDF("plane.urdf")
robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]

end_effector = 6

start = [0.40, 0.00, 0.50]
finish = [0.45, 0.12, 0.42]
steps = 120

for step in range(steps + 1):
    t = step / steps

    # Linear interpolation between start and finish
    target = [
        start[i] + t * (finish[i] - start[i])
        for i in range(3)
    ]

    joint_targets = p.calculateInverseKinematics(
        robot,
        end_effector,
        target
    )

    for joint_index in range(7):
        p.setJointMotorControl2(
            robot,
            joint_index,
            p.POSITION_CONTROL,
            targetPosition=joint_targets[joint_index],
            force=200
        )

    for _ in range(4):
        p.stepSimulation()
        time.sleep(1 / 240)

print("Path complete. Close the PyBullet window to exit.")

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)