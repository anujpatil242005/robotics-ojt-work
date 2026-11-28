import time
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)
p.loadURDF("plane.urdf")

robot = p.loadURDF(
    "kuka_iiwa/model.urdf",
    basePosition=[0, 0, 0],
    useFixedBase=True
)

joint_angles = [p.getJointState(robot, i)[0] for i in range(7)]
step_size = 0.05
time_step = 1 / 240
p.setTimeStep(time_step)

print("Click the PyBullet window, then use 1–7 to select a joint.")
print("Use A to decrease its angle, D to increase it. Press Esc to quit.")

selected_joint = 0

try:
    while p.isConnected():
        keys = p.getKeyboardEvents()

        for key, state in keys.items():
            if state & p.KEY_WAS_TRIGGERED:
                if ord("1") <= key <= ord("7"):
                    selected_joint = key - ord("1")
                    print(f"Selected joint {selected_joint + 1}")

                elif key == ord("a"):
                    joint_angles[selected_joint] -= step_size

                elif key == ord("d"):
                    joint_angles[selected_joint] += step_size

                elif key == 27:  # Escape
                    raise KeyboardInterrupt

        for i in range(7):
            p.setJointMotorControl2(
                robot,
                i,
                p.POSITION_CONTROL,
                targetPosition=joint_angles[i],
                force=200
            )

        p.stepSimulation()
        time.sleep(time_step)

except KeyboardInterrupt:
    pass
finally:
    p.disconnect()