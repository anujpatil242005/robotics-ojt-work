
import pybullet as p
import pybullet_data
import time

# 1. Connect to PyBullet
physicsClient = p.connect(p.GUI)

# 2. Load resources
p.setAdditionalSearchPath(
    pybullet_data.getDataPath()
)

# 3. Set gravity
p.setGravity(0, 0, -9.81)

# 4. Load ground
p.loadURDF("plane.urdf")

# 5. Load KUKA arm
robot = p.loadURDF(
    "kuka_iiwa/model.urdf",
    useFixedBase=True
)

# 6. Get joint count
num_joints = p.getNumJoints(robot)

# 7. Move each joint
for joint_index in range(num_joints):

    p.setJointMotorControl2(
            bodyUniqueId=robot,
            jointIndex=joint_index,
            controlMode=p.POSITION_CONTROL,
            targetPosition=0.5,
            force=200
        )

# 8. Run simulation
while p.isConnected():

    p.stepSimulation()
    time.sleep(1 / 240)
