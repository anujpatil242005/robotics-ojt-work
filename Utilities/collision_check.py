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

target = [0.3, 0.0, 0.5]
angles = p.calculateInverseKinematics(robot, end_effector, target)

for joint, angle in enumerate(angles[:7]):
    p.setJointMotorControl2(
        robot, joint, p.POSITION_CONTROL,
        targetPosition=angle, force=200
    )

for _ in range(240 * 3):
    p.stepSimulation()
    time.sleep(1 / 240)

contacts = p.getContactPoints(bodyA=robot)

if contacts:
    print(f"Contact detected: {len(contacts)} contact point(s)")
    for contact in contacts:
        print("Link index:", contact[3], "| Other body:", contact[2])
else:
    print("No contact detected.")

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)