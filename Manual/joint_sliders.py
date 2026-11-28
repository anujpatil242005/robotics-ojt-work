import time
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)
p.loadURDF("plane.urdf")

robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]
joints = list(range(7))

# Slider ranges are in radians; these are practice ranges.
sliders = [
    p.addUserDebugParameter(
        f"Joint {joint} target (rad)",
        -2.0,
        2.0,
        0.0
    )
    for joint in joints
]

while p.isConnected():
    for joint, slider in zip(joints, sliders):
        target = p.readUserDebugParameter(slider)

        p.setJointMotorControl2(
            bodyUniqueId=robot,
            jointIndex=joint,
            controlMode=p.POSITION_CONTROL,
            targetPosition=target,
            force=200
        )

    p.stepSimulation()
    time.sleep(1 / 240)

p.disconnect()