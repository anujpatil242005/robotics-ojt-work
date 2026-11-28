import time
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)
p.loadURDF("plane.urdf")

robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]

joint_targets = [0.4, -0.5, 0.3, -1.0, 0.2, 0.6, 0.0]

for joint, target in enumerate(joint_targets):
    print(f"Moving joint {joint} to {target:.2f} radians")

    p.setJointMotorControl2(
        robot,
        joint,
        p.POSITION_CONTROL,
        targetPosition=target,
        force=200
    )

    # Wait for this joint to get close to its target
    for _ in range(240 * 5):
        p.stepSimulation()
        time.sleep(1 / 240)

        actual = p.getJointState(robot, joint)[0]
        if abs(actual - target) < 0.02:
            break

    time.sleep(0.5)

print("Finished moving joints one by one.")

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)

p.disconnect()