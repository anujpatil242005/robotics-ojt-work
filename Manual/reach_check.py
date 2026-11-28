import time
import math
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)
p.setTimeStep(1 / 240)

p.loadURDF("plane.urdf")
robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]
end_effector = 6

while p.isConnected():
    try:
        target = [
            float(input("Enter X: ")),
            float(input("Enter Y: ")),
            float(input("Enter Z: ")),
        ]
    except ValueError:
        print("Please enter numbers.")
        continue

    angles = p.calculateInverseKinematics(robot, end_effector, target)

    for joint, angle in enumerate(angles[:7]):
        p.setJointMotorControl2(
            robot, joint, p.POSITION_CONTROL,
            targetPosition=angle, force=200
        )

    for _ in range(240 * 3):
        p.stepSimulation()
        time.sleep(1 / 240)

    actual = p.getLinkState(
        robot, end_effector, computeForwardKinematics=True
    )[4]
    error = math.dist(target, actual)

    print(f"Requested: {target}")
    print(f"Reached:   {[round(v, 3) for v in actual]}")
    print(f"Position error: {error:.3f} m")

p.disconnect()