import pybullet as p
import pybullet_data
import time

# Connect to PyBullet GUI
physicsClient = p.connect(p.GUI)

# Load PyBullet resources
p.setAdditionalSearchPath(
    pybullet_data.getDataPath()
)

# Set gravity
p.setGravity(0, 0, -9.81)

# Load ground plane
plane = p.loadURDF("plane.urdf")

print("Simulation started successfully!")

# Run simulation
while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)