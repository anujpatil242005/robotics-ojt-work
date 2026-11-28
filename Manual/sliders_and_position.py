import time
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)
p.loadURDF("plane.urdf")

robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]
joints = list(range(7))
end_effector_link = 6

sliders = [
    p.addUserDebugParameter(f"Joint {joint} target (rad)", -2.0, 2.0, 0.0)
    for joint in joints
]

print("Move the sliders in the PyBullet window.")
print("End-effector position will print in the terminal.")

step = 0

while p.isConnected():
    for joint, slider in zip(joints, sliders):
        target = p.readUserDebugParameter(slider)
        p.setJointMotorControl2(
            robot,
            joint,
            p.POSITION_CONTROL,
            targetPosition=target,
            force=200
        )

    p.stepSimulation()

    if step % 120 == 0:  # Print twice per second
        link_state = p.getLinkState(robot, end_effector_link)
        x, y, z = link_state[4]
        print(f"End-effector position: x={x:.3f}, y={y:.3f}, z={z:.3f} m")

    step += 1
    time.sleep(1 / 240)

p.disconnect()