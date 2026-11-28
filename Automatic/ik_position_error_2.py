import time
import math
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)
p.loadURDF("plane.urdf")

robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]
end_effector_link = 6
joints = list(range(7))

target_position = [0.4, 0.0, 0.5]

joint_angles = p.calculateInverseKinematics(
    robot,
    end_effector_link,
    target_position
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

actual_position = p.getLinkState(
    robot,
    end_effector_link,
    computeForwardKinematics=True
)[4]

error = math.dist(target_position, actual_position)

print(f"Target position: {target_position}")
print(f"Actual position: {[round(v, 3) for v in actual_position]}")
print(f"Position error: {error:.4f} meters")

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)

p.disconnect()