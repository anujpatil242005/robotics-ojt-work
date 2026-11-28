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

start = [0.4, -0.15, 0.5]
end = [0.4, 0.15, 0.5]
steps = 240

for step in range(steps + 1):
    t = step / steps

    # Smoothstep: slow at the start and finish
    smooth_t = t * t * (3 - 2 * t)

    target = [
        start[i] + (end[i] - start[i]) * smooth_t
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

print("Smooth line movement complete.")

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)

p.disconnect()