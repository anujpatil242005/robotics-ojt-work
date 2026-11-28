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

paused = False
stop = False

print("SPACE = pause/resume | ESC = stop")


def check_keyboard():
    """Check keyboard input and update pause/stop state."""
    global paused, stop

    keys = p.getKeyboardEvents()

    if keys.get(p.B3G_SPACE, 0) & p.KEY_WAS_TRIGGERED:
        paused = not paused
        print("Paused" if paused else "Resumed")

    # Escape is ASCII key code 27 in PyBullet
    if keys.get(27, 0) & p.KEY_WAS_TRIGGERED:
        stop = True


try:
    while not stop:
        check_keyboard()

        if stop:
            break

        if paused:
            p.stepSimulation()
            time.sleep(1 / 240)
            continue

        # Trace each side of the square
        for corner_index in range(len(square_corners) - 1):
            start = square_corners[corner_index]
            end = square_corners[corner_index + 1]

            for step in range(steps_per_side + 1):
                check_keyboard()

                if stop:
                    break

                # Wait here while paused, but keep checking for input
                while paused and not stop:
                    check_keyboard()
                    p.stepSimulation()
                    time.sleep(1 / 240)

                if stop:
                    break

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
                        bodyUniqueId=robot,
                        jointIndex=joint_index,
                        controlMode=p.POSITION_CONTROL,
                        targetPosition=joint_angles[joint_index],
                        force=200
                    )

                p.stepSimulation()
                time.sleep(1 / 240)

            if stop:
                break

finally:
    p.disconnect()