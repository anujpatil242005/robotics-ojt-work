import time
import math
import pybullet as p
import pybullet_data

# 1. Start PyBullet and load the robot
p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())

robot_id = p.loadURDF(
    "kuka_iiwa/model.urdf",
    useFixedBase=True,
)

arm_joints = [0, 1, 2, 3, 4, 5, 6]
end_effector_index = 6

# 2. Create a slider in the PyBullet window
# The slider value is in degrees
joint_slider = p.addUserDebugParameter(
    "Joint 1 angle (degrees)",
    -170,
    170,
    0,
)

print("Move the Joint 1 slider in the PyBullet window.")

# 3. Read the slider and move joint 1 continuously
while p.isConnected():
    angle_degrees = p.readUserDebugParameter(joint_slider)
    angle_radians = math.radians(angle_degrees)

    p.setJointMotorControl2(
        robot_id,
        arm_joints[0],
        p.POSITION_CONTROL,
        targetPosition=angle_radians,
        force=100,
    )

    # Update the simulation
    p.stepSimulation()

    # Print the end-effector's XYZ position
    position = p.getLinkState(
        robot_id,
        end_effector_index,
    )[4]

    print(
        f"\rEnd-effector XYZ: "
        f"X={position[0]:.3f}, "
        f"Y={position[1]:.3f}, "
        f"Z={position[2]:.3f}",
        end="",
        flush=True,
    )

    time.sleep(1 / 240)