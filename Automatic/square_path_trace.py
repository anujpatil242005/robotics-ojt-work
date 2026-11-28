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

end_effector = 6
joint_count = 7

square_corners = [
    [0.4, -0.15, 0.5],
    [0.4,  0.15, 0.5],
    [0.7,  0.15, 0.5],
    [0.7, -0.15, 0.5],
    [0.4, -0.15, 0.5]
]

target_orientation = p.getQuaternionFromEuler([0, 0, 0])
steps_per_side = 120

previous_position = None

print("Tracing the square path. Close the PyBullet window to stop.")

try:
    for corner_index in range(len(square_corners) - 1):
        start = square_corners[corner_index]
        end = square_corners[corner_index + 1]

        for step in range(steps_per_side + 1):
            fraction = step / steps_per_side

            target_position = [
                start[axis] + fraction * (end[axis] - start[axis])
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
                    force=200
                )

            p.stepSimulation()

            # Get the end effector's actual position
            actual_position = p.getLinkState(
                robot,
                end_effector,
                computeForwardKinematics=True
            )[4]

            # Draw a blue line from its previous position
            if previous_position is not None:
                p.addUserDebugLine(
                    previous_position,
                    actual_position,
                    lineColorRGB=[0, 0, 1],
                    lineWidth=2,
                    lifeTime=0
                )

            previous_position = actual_position
            time.sleep(1 / 240)

finally:
    p.disconnect()