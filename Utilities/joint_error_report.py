import time
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)
p.loadURDF("plane.urdf")

robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]
joints = list(range(7))

target_angles = [0.3, -0.4, 0.2, -1.0, 0.1, 0.6, 0.0]

for joint, target in zip(joints, target_angles):
    p.setJointMotorControl2(
        robot,
        joint,
        p.POSITION_CONTROL,
        targetPosition=target,
        force=200
    )

# Give the arm time to move toward the targets
for _ in range(240 * 5):
    p.stepSimulation()
    time.sleep(1 / 240)

print("\nJoint | Target (rad) | Actual (rad) | Error (rad)")
print("-" * 52)

for joint, target in zip(joints, target_angles):
    actual = p.getJointState(robot, joint)[0]
    error = abs(target - actual)

    print(
        f"{joint:>5} | {target:>12.3f} | "
        f"{actual:>12.3f} | {error:>10.3f}"
    )

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)

p.disconnect()
