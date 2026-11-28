
import time
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)

p.loadURDF("plane.urdf")

robot_id = p.loadURDF(
    "kuka_iiwa/model.urdf",
    basePosition=[0, 0, 0],
    useFixedBase=True,
)

arm_joints = [0, 1, 2, 3, 4, 5, 6]
end_effector_index = 6

# Read joint limits for the IK solver
lower_limits = []
upper_limits = []
joint_ranges = []
rest_poses = []

for joint_index in arm_joints:
    info = p.getJointInfo(robot_id, joint_index)
    lower, upper = info[8], info[9]

    lower_limits.append(lower)
    upper_limits.append(upper)
    joint_ranges.append(upper - lower)
    rest_poses.append(p.getJointState(robot_id, joint_index)[0])

# Start at the end effector's current position
start_position = list(
    p.getLinkState(robot_id, end_effector_index)[4]
)

# Destination point, in metres
end_position = [0.3, 0.2, 0.4]

print("Start:", start_position)
print("Destination:", end_position)

# Mark the destination with a red sphere
marker = p.createVisualShape(
    p.GEOM_SPHERE,
    radius=0.025,
    rgbaColor=[1, 0, 0, 1],
)
p.createMultiBody(
    baseMass=0,
    baseVisualShapeIndex=marker,
    basePosition=end_position,
)

# Interpolate the end-effector position along a straight line
steps = 240

for step in range(steps + 1):
    fraction = step / steps

    target_position = [
        start_position[i]
        + fraction * (end_position[i] - start_position[i])
        for i in range(3)
    ]

    joint_angles = p.calculateInverseKinematics(
        robot_id,
        end_effector_index,
        target_position,
        lowerLimits=lower_limits,
        upperLimits=upper_limits,
        jointRanges=joint_ranges,
        restPoses=rest_poses,
        maxNumIterations=200,
        residualThreshold=1e-5,
    )

    for joint_index, angle in zip(arm_joints, joint_angles):
        p.setJointMotorControl2(
            robot_id,
            joint_index,
            p.POSITION_CONTROL,
            targetPosition=angle,
            force=200,
        )

    p.stepSimulation()
    time.sleep(1 / 240)

# Check how close the end effector got to the destination
actual_position = p.getLinkState(
    robot_id,
    end_effector_index,
)[4]

distance = sum(
    (actual_position[i] - end_position[i]) ** 2
    for i in range(3)
) ** 0.5

print("Actual end-effector position:", actual_position)
print("Distance from destination:", distance, "metres")

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)