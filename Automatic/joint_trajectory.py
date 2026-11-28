import time
import pybullet as p
import pybullet_data

# Start PyBullet
physics_client = p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)

p.loadURDF("plane.urdf")

robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]
p.resetBasePositionAndOrientation(robot, [0, 0, 0], [0, 0, 0, 1])

# The KUKA arm has 7 revolute joints: indices 0 through 6
joint_indices = list(range(7))

# Read the current joint angles as the starting pose
start_angles = [
    p.getJointState(robot, joint)[0]
    for joint in joint_indices
]

# A different target pose, in radians
target_angles = [0.4, -0.5, 0.3, -1.2, 0.2, 0.8, 0.0]

steps = 240

for step in range(steps + 1):
    t = step / steps

    # Smoothstep easing: starts and finishes gently
    smooth_t = t * t * (3 - 2 * t)

    for i, joint in enumerate(joint_indices):
        angle = start_angles[i] + (
            target_angles[i] - start_angles[i]
        ) * smooth_t

        p.setJointMotorControl2(
            bodyUniqueId=robot,
            jointIndex=joint,
            controlMode=p.POSITION_CONTROL,
            targetPosition=angle,
            force=200
        )

    p.stepSimulation()
    time.sleep(1 / 240)

print("Trajectory complete. Close the PyBullet window to exit.")
while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)

p.disconnect()