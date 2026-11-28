import time
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)
p.loadURDF("plane.urdf")

robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]
joints = list(range(7))

pose_a = [0.0, -0.4, 0.0, -1.0, 0.0, 0.6, 0.0]
pose_b = [0.5, -0.7, 0.3, -1.2, 0.2, 0.8, -0.3]

def move_to_pose(target_angles):
    for joint, target in zip(joints, target_angles):
        p.setJointMotorControl2(
            robot,
            joint,
            p.POSITION_CONTROL,
            targetPosition=target,
            force=200
        )

    # Wait until all joints are close to their targets
    for _ in range(240 * 8):
        p.stepSimulation()
        time.sleep(1 / 240)

        actual_angles = [
            p.getJointState(robot, joint)[0]
            for joint in joints
        ]

        if all(
            abs(target - actual) < 0.02
            for target, actual in zip(target_angles, actual_angles)
        ):
            return

    print("Timed out while moving to pose.")

for cycle in range(3):
    print(f"Cycle {cycle + 1}: moving to pose A")
    move_to_pose(pose_a)

    print(f"Cycle {cycle + 1}: moving to pose B")
    move_to_pose(pose_b)

print("Finished 3 cycles.")

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)

p.disconnect()