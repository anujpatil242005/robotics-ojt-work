import time
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)
p.loadURDF("plane.urdf")

robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]
joints = list(range(7))

# Example practice limits for each joint, in radians
lower_limits = [-2.0, -1.5, -2.0, -1.5, -2.0, -1.5, -2.0]
upper_limits = [ 2.0,  1.5,  2.0,  1.5,  2.0,  1.5,  2.0]

# Deliberately includes values outside the practice limits
requested_angles = [2.5, -2.0, 1.0, 0.5, -3.0, 1.0, 2.2]

safe_angles = []

for i, angle in enumerate(requested_angles):
    safe_angle = max(
        lower_limits[i],
        min(angle, upper_limits[i])
    )
    safe_angles.append(safe_angle)

    if safe_angle != angle:
        print(
            f"Joint {i}: {angle:.2f} rad clamped "
            f"to {safe_angle:.2f} rad"
        )

for joint, target in zip(joints, safe_angles):
    p.setJointMotorControl2(
        robot,
        joint,
        p.POSITION_CONTROL,
        targetPosition=target,
        force=200
    )

for _ in range(240 * 5):
    p.stepSimulation()
    time.sleep(1 / 240)

print("Arm reached the clamped target pose.")

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)

p.disconnect()