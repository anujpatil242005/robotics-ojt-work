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

end_effector = 6
joint_count = 7

# Triangle corners, in meters
corners = [
    [0.45, -0.10, 0.45],
    [0.65,  0.00, 0.55],
    [0.45,  0.10, 0.45],
    [0.45, -0.10, 0.45]
]

points_per_side = 120
target_orientation = p.getQuaternionFromEuler([0, 0, 0])

previous_position = None

print("Tracing the triangle. Close the PyBullet window to stop.")

try:
    for side in range(len(corners) - 1):
        start = corners[side]
        end = corners[side + 1]

        for step in range(points_per_side + 1):
            t = step / points_per_side

            target_position = [
                start[axis] + t * (end[axis] - start[axis])
                for axis in range(3)
            ]

            joint_angles = p.calculateInverseKinematics(
                robot,
                end_effector,
                target_position,
                targetOrientation=target_orientation
            )

            for joint_index in range(joint_count):
                p.setJointMotorControl2(
                    robot,
                    joint_index,
                    p.POSITION_CONTROL,
                    targetPosition=joint_angles[joint_index],
                    force=200,
                    maxVelocity=1
                )

            for _ in range(8):
                p.stepSimulation()
                time.sleep(1 / 240)

            actual_position = p.getLinkState(
                robot,
                end_effector,
                computeForwardKinematics=True
            )[4]

            if previous_position is not None:
                p.addUserDebugLine(
                    previous_position,
                    actual_position,
                    lineColorRGB=[0, 0, 1],
                    lineWidth=2,
                    lifeTime=0
                )

            previous_position = actual_position

    print("Triangle path finished.")

    while p.isConnected():
        p.stepSimulation()
        time.sleep(1 / 240)

except KeyboardInterrupt:
    pass

finally:
    if p.isConnected():
        p.disconnect()