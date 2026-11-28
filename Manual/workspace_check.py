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

# Practice boundary (meters); not the robot's certified safe workspace
X_MIN, X_MAX = 0.2, 0.5
Y_MIN, Y_MAX = -0.3, 0.3
Z_MIN, Z_MAX = 0.3, 0.8

def inside_workspace(target):
    x, y, z = target
    return (
        X_MIN <= x <= X_MAX
        and Y_MIN <= y <= Y_MAX
        and Z_MIN <= z <= Z_MAX
    )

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

    if not inside_workspace(target):
        print("Outside the practice boundary; target rejected.")
        continue

    angles = p.calculateInverseKinematics(robot, end_effector, target)

    for joint, angle in enumerate(angles[:7]):
        p.setJointMotorControl2(
            robot, joint, p.POSITION_CONTROL,
            targetPosition=angle, force=200
        )

    for _ in range(240 * 2):
        p.stepSimulation()
        time.sleep(1 / 240)

    print("Target command complete.")

p.disconnect()