import time

import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)

p.loadURDF("plane.urdf")
robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]

end_effector = 6

# Reachable target positions (x, y, z), in meters
waypoints = [
    [0.40,  0.00, 0.50],
    [0.45,  0.10, 0.45],
    [0.40, -0.10, 0.45],
    [0.40,  0.00, 0.50],
]

for target in waypoints:
    joint_targets = p.calculateInverseKinematics(
        robot,
        end_effector,
        target
    )

    for joint_index in range(7):
        p.setJointMotorControl2(
            robot,
            joint_index,
            p.POSITION_CONTROL,
            targetPosition=joint_targets[joint_index],
            force=200
        )

    # Give the arm time to move toward this waypoint
    for _ in range(720):  # 3 seconds at 240 Hz
        p.stepSimulation()
        time.sleep(1 / 240)

print("Waypoint sequence complete. Close the PyBullet window to exit.")

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)