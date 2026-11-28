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


def move_to(x, y, z):
    target = [x, y, z]

    joint_angles = p.calculateInverseKinematics(
        robot, end_effector, target
    )

    for joint, angle in enumerate(joint_angles[:7]):
        p.setJointMotorControl2(
            robot,
            joint,
            p.POSITION_CONTROL,
            targetPosition=angle,
            force=200,
        )

    # Let the arm move toward the target
    for _ in range(240 * 2):
        p.stepSimulation()
        time.sleep(1 / 240)

    actual_position = p.getLinkState(
        robot,
        end_effector,
        computeForwardKinematics=True,
    )[4]

    error = math.dist(target, actual_position)

    print(f"Actual position: {[round(v, 3) for v in actual_position]}")
    print(f"Distance from target: {error:.3f} m")


while p.isConnected():
    try:
        x = float(input("Enter X (e.g. 0.3): "))
        y = float(input("Enter Y (e.g. 0.0): "))
        z = float(input("Enter Z (e.g. 0.5): "))
    except ValueError:
        print("Please enter numeric coordinates.")
        continue

    move_to(x, y, z)