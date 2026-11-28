import time
import math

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

end_effector = 6
joint_count = 7

# A reachable target, in meters
target = [0.45, 0.0, 0.50]

# Calculate joint angles without forcing an end-effector orientation
joint_angles = p.calculateInverseKinematics(
    robot,
    end_effector,
    target
)

for joint_index in range(joint_count):
    p.setJointMotorControl2(
        robot,
        joint_index,
        p.POSITION_CONTROL,
        targetPosition=joint_angles[joint_index],
        force=200,
        maxVelocity=0.5
    )

# Move the arm toward the target
for _ in range(1200):
    p.stepSimulation()
    time.sleep(1 / 240)

actual = p.getLinkState(
    robot,
    end_effector,
    computeForwardKinematics=True
)[4]

error = math.sqrt(sum(
    (target[i] - actual[i]) ** 2
    for i in range(3)
))

print(f"Target XYZ: {target}")
print(f"Actual XYZ: {[round(v, 4) for v in actual]}")
print(f"Position error: {error:.4f} m ({error * 100:.2f} cm)")
print("Motion finished. Close the PyBullet window to exit.")

input("Press Enter in this terminal to close PyBullet...")
p.disconnect()