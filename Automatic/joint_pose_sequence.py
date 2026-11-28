import time
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)

p.loadURDF("plane.urdf")
robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]

poses = [
    [0.3, -0.5, 0.4, -1.0, 0.2, 0.7, 0.0],
    [-0.3, -0.3, -0.4, -0.8, -0.2, 0.5, 0.3],
]

def move_to_pose(target_angles):
    for joint_index, angle in enumerate(target_angles):
        p.setJointMotorControl2(
            robot,
            joint_index,
            p.POSITION_CONTROL,
            targetPosition=angle,
            force=200
        )

    # Allow time for the arm to approach the pose
    for _ in range(720):  # 3 seconds at 240 Hz
        p.stepSimulation()
        time.sleep(1 / 240)

while p.isConnected():
    for pose in poses:
        move_to_pose(pose)