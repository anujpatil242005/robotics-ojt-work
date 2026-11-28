
import pybullet as p
import pybullet_data
import time

# 1. Connect to PyBullet GUI
physicsClient = p.connect(p.GUI)

# 2. Load PyBullet resources
p.setAdditionalSearchPath(
    pybullet_data.getDataPath()
)

# 3. Set gravity
p.setGravity(0, 0, -9.81)

# 4. Load ground plane
plane = p.loadURDF("plane.urdf")

# 5. Load KUKA robotic arm
robot = p.loadURDF(
    "kuka_iiwa/model.urdf",
    basePosition=[0, 0, 0],
    useFixedBase=True
)

print("Robotic arm loaded successfully!")

# 6. Run simulation
while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)
# Adjust camera position
p.resetDebugVisualizerCamera(
    cameraDistance=1.5,
    cameraYaw=45,
    cameraPitch=-30,
    cameraTargetPosition=[0, 0, 0.5]
)
robot = p.loadURDF(
    "kuka_iiwa/model.urdf",
    basePosition=[0, 0, 0],
    useFixedBase=True
)

# Set camera view
p.resetDebugVisualizerCamera(
    cameraDistance=1.5,
    cameraYaw=45,
    cameraPitch=-30,
    cameraTargetPosition=[0, 0, 0.5]
)

print("Robotic arm loaded successfully!")