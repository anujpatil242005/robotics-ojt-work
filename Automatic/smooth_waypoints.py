import time
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)
p.setTimeStep(1 / 240)

p.loadURDF("plane.urdf")
robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]
end_effector = 6

waypoints = [
    [0.3, 0.0, 0.5],
    [0.3, 0.2, 0.5],
    [0.3, 0.2, 0.7],
    [0.3, 0.0, 0.7],
    [0.3, 0.0, 0.5],
]

steps_per_segment = 240  # 1 second per segment

while p.isConnected():
    for start, end in zip(waypoints, waypoints[1:]):
        for step in range(steps_per_segment):
            t = (step + 1) / steps_per_segment

            # Interpolate the target position
            target = [
                start[i] + (end[i] - start[i]) * t
                for i in range(3)
            ]

            joint_angles = p.calculateInverseKinematics(
                robot, end_effector, target
            )

            for joint, angle in enumerate(joint_angles[:7]):
                p.setJointMotorControl2(
                    robot,
                    joint,
                    p.POSITION_CONTROL,
                    targetPosition=angle,
                    force=200,
                )

            p.stepSimulation()
            time.sleep(1 / 240)