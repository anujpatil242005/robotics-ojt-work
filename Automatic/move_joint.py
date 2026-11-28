
import pybullet as p
import pybullet_data
import time

# 1. Connect to PyBullet GUI
physicsClient = p.connect(p.GUI)

# 2. Load simulation resources
p.setAdditionalSearchPath(
    pybullet_data.getDataPath()
)

# 3. Configure physics
p.setGravity(0, 0, -9.81)
p.setTimeStep(1 / 240)

# 4. Load ground and robot
plane = p.loadURDF("plane.urdf")

robot = p.loadURDF(
    "kuka_iiwa/model.urdf",
    useFixedBase=True
)

# 5. Set camera
p.resetDebugVisualizerCamera(
    cameraDistance=1.5,
    cameraYaw=45,
    cameraPitch=-30,
    cameraTargetPosition=[0, 0, 0.5]
)

# 6. Identify movable arm joints
arm_joints = []

for i in range(p.getNumJoints(robot)):
    info = p.getJointInfo(robot, i)

    if info[2] == p.JOINT_REVOLUTE:
        arm_joints.append(i)

print("Arm joints:", arm_joints)

# 7. Set target position for each joint
for joint_index in arm_joints:

    # Move only joint index 1
    if joint_index == 1:
        target_angle = 0.5
    else:
        target_angle = 0.0

    p.setJointMotorControl2(
        bodyUniqueId=robot,
        jointIndex=joint_index,
        controlMode=p.POSITION_CONTROL,
        targetPosition=target_angle,
        force=100
    )

print("Joint movement command sent!")

# 8. Run simulation
try:
    while p.isConnected():
        p.stepSimulation()
        time.sleep(1 / 240)

except KeyboardInterrupt:
    print("Simulation stopped.")

finally:
    if p.isConnected():
        p.disconnect()
