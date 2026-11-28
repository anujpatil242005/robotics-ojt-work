import time
import pybullet as p
import pybullet_data

# Start PyBullet
p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)

# Load the ground and KUKA arm
p.loadURDF("plane.urdf")
robot_id = p.loadURDF(
    "kuka_iiwa/model.urdf",
    basePosition=[0, 0, 0],
    useFixedBase=True,
)

arm_joints = [0, 1, 2, 3, 4, 5, 6]
end_effector_index = 6

# Set joint angles in degrees, then convert to radians
target_angles_degrees = [0, 60, 0, -120, 0, 65, 0]
target_angles = [
    angle * 3.14159265 / 180
    for angle in target_angles_degrees
]

# Move the joints to those angles
for joint_index, angle in zip(arm_joints, target_angles):
    p.setJointMotorControl2(
        robot_id,
        joint_index,
        p.POSITION_CONTROL,
        targetPosition=angle,
        force=200,
    )

# Let the arm move for about 3 seconds
for _ in range(240 * 3):
    p.stepSimulation()
    time.sleep(1 / 240)

# Read the end-effector's actual world position
link_state = p.getLinkState(robot_id, end_effector_index)
position = link_state[4]

print("Joint angles (degrees):", target_angles_degrees)
print("End-effector position (metres):", position)

# Keep the simulation open
while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)