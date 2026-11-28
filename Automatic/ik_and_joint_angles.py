import time
import math
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)

p.loadURDF("plane.urdf")
robot_id = p.loadURDF(
    "kuka_iiwa/model.urdf",
    useFixedBase=True,
)

arm_joints = [0, 1, 2, 3, 4, 5, 6]
end_effector_index = 6

# Target position in metres
target_position = [0.3, 0.2, 0.4]

# Calculate joint angles needed to reach the target
joint_angles = p.calculateInverseKinematics(
    robot_id,
    end_effector_index,
    target_position,
    maxNumIterations=200,
    residualThreshold=1e-5,
)

print("Target position:", target_position)
print("\nCalculated joint angles:")

for joint_index, angle in zip(arm_joints, joint_angles):
    joint_name = p.getJointInfo(robot_id, joint_index)[1].decode("utf-8")
    print(f"{joint_name}: {math.degrees(angle):.2f} degrees")

# Move the arm to those angles
for joint_index, angle in zip(arm_joints, joint_angles):
    p.setJointMotorControl2(
        robot_id,
        joint_index,
        p.POSITION_CONTROL,
        targetPosition=angle,
        force=200,
    )

# Allow time for the arm to move
for _ in range(240 * 3):
    p.stepSimulation()
    time.sleep(1 / 240)

# Report the actual end-effector position
actual_position = p.getLinkState(
    robot_id,
    end_effector_index,
)[4]

print("\nActual end-effector position:", actual_position)

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)