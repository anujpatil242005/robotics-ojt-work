import math
import time
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)
p.loadURDF("plane.urdf")

robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]
end_effector_link = 6
joints = list(range(7))

center = [0.5, 0.0, 0.5]
radius = 0.1
steps = 240
previous_position = None

for step in range(steps + 1):
    angle = 2 * math.pi * step / steps
    target = [
        center[0] + radius * math.cos(angle),
        center[1] + radius * math.sin(angle),
        center[2]
    ]

    joint_angles = p.calculateInverseKinematics(
        robot, end_effector_link, target
    )

    for joint, joint_angle in zip(joints, joint_angles):
        p.setJointMotorControl2(
            robot, joint, p.POSITION_CONTROL,
            targetPosition=joint_angle, force=200
        )

    p.stepSimulation()

    actual_position = p.getLinkState(
        robot, end_effector_link, computeForwardKinematics=True
    )[4]

    if previous_position is not None:
        p.addUserDebugLine(
            previous_position,
            actual_position,
            [0, 0, 1],
            lineWidth=2,
            lifeTime=0
        )

    previous_position = actual_position
    time.sleep(1 / 240)

print("Path drawing complete. Close the PyBullet window to exit.")

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)

p.disconnect()