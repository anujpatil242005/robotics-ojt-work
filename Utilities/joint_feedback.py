import time
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setTimeStep(1 / 240)

p.loadURDF("plane.urdf")
robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]

while p.isConnected():
    p.stepSimulation()

    angles = [
        p.getJointState(robot, joint)[0]
        for joint in range(7)
    ]
    print(
        "Joint angles (rad):",
        [round(angle, 2) for angle in angles]
    )

    time.sleep(0.5)