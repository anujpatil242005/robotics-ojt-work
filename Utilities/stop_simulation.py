import time
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)
p.loadURDF("plane.urdf")

robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]

print("Simulation is running. Press q in this terminal to quit.")

while p.isConnected():
    keys = p.getKeyboardEvents()

    if ord("q") in keys and keys[ord("q")] & p.KEY_WAS_TRIGGERED:
        break

    p.stepSimulation()
    time.sleep(1 / 240)

p.disconnect()
print("Simulation stopped.")