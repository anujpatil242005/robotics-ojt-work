import time
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)
p.setTimeStep(1 / 240)

p.loadURDF("plane.urdf")
robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]
end_effector = 6

waypoints = [
    [0.3, 0.0, 0.5],
    [0.3, 0.2, 0.5],
    [0.3, 0.2, 0.7],
    [0.3, 0.0, 0.7],
]

for target in waypoints:
    joint_angles = p.calculateInverseKinematics(
        robot, end_effector, target
    )

    for joint, angle in enumerate(joint_angles[:7]):
        p.setJointMotorControl2(
            robot, joint, p.POSITION_CONTROL,
            targetPosition=angle, force=200
        )

    # Allow time to reach this waypoint
    for _ in range(240 * 2):
        p.stepSimulation()
        time.sleep(1 / 240)

print("Finished the waypoint sequence.")

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)