import time
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)
p.loadURDF("plane.urdf")

robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]
end_effector_link = 6
joints = list(range(7))

target_position = [0.45, 0.0, 0.5]

# Orientation is given as roll, pitch, yaw in radians.
target_orientation = p.getQuaternionFromEuler([0, 0, 1.0])

joint_angles = p.calculateInverseKinematics(
    robot,
    end_effector_link,
    target_position,
    targetOrientation=target_orientation
)

for joint, angle in zip(joints, joint_angles):
    p.setJointMotorControl2(
        robot,
        joint,
        p.POSITION_CONTROL,
        targetPosition=angle,
        force=200
    )

for _ in range(240 * 5):
    p.stepSimulation()
    time.sleep(1 / 240)

print("Position and orientation target sent.")

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)

p.disconnect()