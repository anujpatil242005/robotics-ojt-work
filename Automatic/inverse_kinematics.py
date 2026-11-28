import time
import pybullet as p
import pybullet_data

# 1. Start PyBullet and load the scene
physics_client = p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)

p.loadURDF("plane.urdf")

robot_id = p.loadURDF(
    "kuka_iiwa/model.urdf",
    basePosition=[0, 0, 0],
    useFixedBase=True,
)

# 2. Find the robot's revolute joints
arm_joints = [
    index
    for index in range(p.getNumJoints(robot_id))
    if p.getJointInfo(robot_id, index)[2] == p.JOINT_REVOLUTE
]
print("Arm joints:", arm_joints)

# 3. Set the end-effector link
end_effector_index = 6

# 4. Read joint limits for the IK solver
lower_limits = []
upper_limits = []
joint_ranges = []
rest_poses = []

for joint_index in arm_joints:
    info = p.getJointInfo(robot_id, joint_index)
    lower = info[8]
    upper = info[9]

    lower_limits.append(lower)
    upper_limits.append(upper)
    joint_ranges.append(upper - lower)
    rest_poses.append(p.getJointState(robot_id, joint_index)[0])

# 5. Target positions in metres
targets = [
    [0.2, -0.3, 0.5],
    [0.3,  0.2, 0.4],
    [0.4,  0.0, 0.3],
]

# 6. Show each target as a small red sphere
marker_shape = p.createVisualShape(
    p.GEOM_SPHERE,
    radius=0.025,
    rgbaColor=[1, 0, 0, 1],
)

for target in targets:
    p.createMultiBody(
        baseMass=0,
        baseVisualShapeIndex=marker_shape,
        basePosition=target,
    )

# 7. Move smoothly between consecutive targets
steps_per_segment = 120

for segment in range(len(targets) - 1):
    start_position = targets[segment]
    end_position = targets[segment + 1]

    print(f"\nMoving from {start_position} to {end_position}")

    for step in range(steps_per_segment + 1):
        fraction = step / steps_per_segment

        # Calculate an intermediate point on the straight line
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

        # Ask each joint to move toward its calculated angle
        for joint_index, angle in zip(arm_joints, joint_angles):
            p.setJointMotorControl2(
                robot_id,
                joint_index,
                p.POSITION_CONTROL,
                targetPosition=angle,
                force=500,
            )

        p.stepSimulation()
        time.sleep(1 / 240)

# 8. Check the final position
actual_position = p.getLinkState(
    robot_id,
    end_effector_index,
)[4]

final_target = targets[-1]
distance = sum(
    (actual_position[i] - final_target[i]) ** 2
    for i in range(3)
) ** 0.5

print("\nFinal target:", final_target)
print("Actual end-effector position:", actual_position)
print("Distance from final target:", distance, "metres")

if distance <= 0.01:
    print("Final target reached within 1 cm!")
else:
    print("Final target is more than 1 cm away.")

print("\nSmooth path completed. Close the PyBullet window to exit.")

# 9. Keep the simulation open until you close the GUI
while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)