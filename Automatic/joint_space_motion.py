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

joint_count = 7

# Joint angles are in radians
home_pose = [0, 0, 0, 0, 0, 0, 0]
pose_a = [0.3, 0.4, 0.0, -0.8, 0.0, 0.6, 0.0]
pose_b = [-0.4, 0.2, 0.0, -1.0, 0.2, 0.5, 0.3]


def move_to_joint_pose(target_angles, steps=180):
    start_angles = [
        p.getJointState(robot, i)[0]
        for i in range(joint_count)
    ]

    for step in range(steps + 1):
        t = step / steps

        # Smooth interpolation between current and target joint angles
        smooth_t = 3 * t**2 - 2 * t**3

        for joint_index in range(joint_count):
            angle = (
                start_angles[joint_index]
                + smooth_t * (target_angles[joint_index] - start_angles[joint_index])
            )

            p.setJointMotorControl2(
                robot,
                joint_index,
                p.POSITION_CONTROL,
                targetPosition=angle,
                force=200,
                maxVelocity=1
            )

        p.stepSimulation()
        time.sleep(1 / 240)


print("Moving to home pose...")
move_to_joint_pose(home_pose)

print("Moving to pose A...")
move_to_joint_pose(pose_a)

print("Moving to pose B...")
move_to_joint_pose(pose_b)

print("Returning home...")
move_to_joint_pose(home_pose)

print("Motion complete. Close the PyBullet window to exit.")

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)