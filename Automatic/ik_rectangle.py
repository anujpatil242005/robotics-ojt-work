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

corners = [
    [0.4, -0.15, 0.5],
    [0.4,  0.15, 0.5],
    [0.6,  0.15, 0.5],
    [0.6, -0.15, 0.5],
    [0.4, -0.15, 0.5],  # Return to the start
]

steps_per_side = 120

for side in range(len(corners) - 1):
    start = corners[side]
    end = corners[side + 1]

    for step in range(steps_per_side + 1):
        t = step / steps_per_side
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

print("Rectangle path complete.")

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)

p.disconnect()
