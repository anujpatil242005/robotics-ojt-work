import pybullet as p
import pybullet_data
import time

physics_client = p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)

plane = p.loadURDF("plane.urdf")
robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]

# Move the arm to a test pose
for joint_index in range(7):
    p.setJointMotorControl2(
        robot,
        joint_index,
        p.POSITION_CONTROL,
        targetPosition=0.3,
        force=200
    )

for _ in range(240):
    p.stepSimulation()
    time.sleep(1 / 240)

# Ask PyBullet to update and report contacts
p.performCollisionDetection()
contacts = p.getContactPoints(bodyA=robot)

if contacts:
    print(f"Collision/contact detected: {len(contacts)} contact point(s)")
    for contact in contacts:
        print("Link A:", contact[3], "| Link B:", contact[4])
else:
    print("No contact detected between the robot and other bodies.")

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)