import time
import math
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)
p.loadURDF("plane.urdf")

robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]
end_effector_link = 6
joints = list(range(7))

start = [0.4, -0.15, 0.5]
end = [0.4, 0.15, 0.5]
steps = 120

for step in range(steps + 1):
    t = step / steps
    target = [
        start[i] + (end[i] - start[i]) * t
        for i in range(3)
    ]

    joint_angles = p.calculateInverseKinematics(
        robot, end_effector_link, target
    )

    for joint, angle in zip(joints, joint_angles):
        p.setJointMotorControl2(
            robot,
            joint,
            p.POSITION_CONTROL,
            targetPosition=angle,
            force=200
        )

    p.stepSimulation()
    time.sleep(1 / 240)

    actual = p.getLinkState(
        robot, end_effector_link, computeForwardKinematics=True
    )[4]
    error = math.dist(target, actual)

    if step % 20 == 0:
        print(f"Target: {target} | Error: {error:.3f} m")

print("Line movement complete.")

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)

p.disconnect()