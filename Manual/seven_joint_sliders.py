import time
import math
import pybullet as p
import pybullet_data

# Start PyBullet and load the robot
p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())

robot_id = p.loadURDF(
    "kuka_iiwa/model.urdf",
    useFixedBase=True,
)

# Find the robot's revolute joints
arm_joints = [
    i
    for i in range(p.getNumJoints(robot_id))
    if p.getJointInfo(robot_id, i)[2] == p.JOINT_REVOLUTE
]

end_effector_index = 6

# Create a slider for each joint, using its URDF limits
sliders = []

for joint_index in arm_joints:
    info = p.getJointInfo(robot_id, joint_index)
    joint_name = info[1].decode("utf-8")

    lower_degrees = math.degrees(info[8])
    upper_degrees = math.degrees(info[9])

    slider = p.addUserDebugParameter(
        f"{joint_name} angle (degrees)",
        lower_degrees,
        upper_degrees,
        0,
    )
    sliders.append(slider)

print("Use the sliders in the PyBullet window to control each joint.")

# Continuously read the sliders and command the joints
while p.isConnected():
    for joint_index, slider in zip(arm_joints, sliders):
        angle_degrees = p.readUserDebugParameter(slider)
        angle_radians = math.radians(angle_degrees)

        p.setJointMotorControl2(
            robot_id,
            joint_index,
            p.POSITION_CONTROL,
            targetPosition=angle_radians,
            force=100,
        )

    p.stepSimulation()

    # Show the end-effector position in the terminal
    position = p.getLinkState(robot_id, end_effector_index)[4]
    print(
        f"\rEnd-effector XYZ: "
        f"X={position[0]:.3f}, "
        f"Y={position[1]:.3f}, "
        f"Z={position[2]:.3f}",
        end="",
        flush=True,
    )

    time.sleep(1 / 240)