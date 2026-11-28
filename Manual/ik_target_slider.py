import time

import pybullet as p
import pybullet_data


# Start PyBullet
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

# Create one slider for each joint, in degrees
joint_sliders = []

for joint_index in range(joint_count):
    slider = p.addUserDebugParameter(
        f"Joint {joint_index + 1} (degrees)",
        -170,
        170,
        0
    )
    joint_sliders.append(slider)

# ID for the live XYZ display
position_text = -1

print("Move the joint sliders to see the end-effector XYZ position.")


while True:
    # Read each slider and command its joint
    for joint_index in range(joint_count):
        angle_degrees = p.readUserDebugParameter(
            joint_sliders[joint_index]
        )

        angle_radians = angle_degrees * 3.141592653589793 / 180

        p.setJointMotorControl2(
            bodyUniqueId=robot,
            jointIndex=joint_index,
            controlMode=p.POSITION_CONTROL,
            targetPosition=angle_radians,
            force=200
        )

    p.stepSimulation()

    # Read the end-effector's actual world position
    link_state = p.getLinkState(robot, end_effector)
    position = link_state[4]

    # Replace the previous XYZ display
    if position_text != -1:
        p.removeUserDebugItem(position_text)

    position_text = p.addUserDebugText(
        text=(
            f"End-effector XYZ: "
            f"{position[0]:.3f}, "
            f"{position[1]:.3f}, "
            f"{position[2]:.3f} m"
        ),
        textPosition=[0, 0, 1.0],
        textColorRGB=[0, 0, 0],
        textSize=1.5
    )

    time.sleep(1 / 240)