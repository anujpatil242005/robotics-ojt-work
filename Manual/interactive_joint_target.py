import threading
import time

import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)
p.loadURDF("plane.urdf")

robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]
joints = list(range(7))

target_angles = [0.0] * 7
target_lock = threading.Lock()
running = True


def read_targets():
    global running

    while running:
        try:
            entered = input(
                "\nEnter 7 joint angles in radians, separated by spaces: "
            )
            values = [float(value) for value in entered.split()]

            if len(values) != 7:
                print("Please enter exactly 7 numbers.")
                continue

            with target_lock:
                target_angles[:] = values

            print("Target updated.")
        except ValueError:
            print("Invalid input. Enter numbers only.")
        except EOFError:
            running = False
            break


input_thread = threading.Thread(target=read_targets, daemon=True)
input_thread.start()

while p.isConnected() and running:
    with target_lock:
        current_targets = target_angles.copy()

    for joint, target in zip(joints, current_targets):
        p.setJointMotorControl2(
            robot,
            joint,
            p.POSITION_CONTROL,
            targetPosition=target,
            force=200
        )

    p.stepSimulation()
    time.sleep(1 / 240)

p.disconnect()