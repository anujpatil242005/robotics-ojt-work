import time
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)
p.loadURDF("plane.urdf")

robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]
joints = list(range(7))

pose_a = [0.0, -0.4, 0.0, -1.0, 0.0, 0.6, 0.0]
pose_b = [0.5, -0.7, 0.3, -1.2, 0.2, 0.8, -0.3]

def move_smoothly(start_pose, end_pose, duration=3.0):
    steps = int(duration * 240)

    for step in range(steps + 1):
        t = step / steps
        smooth_t = t * t * (3 - 2 * t)

        for joint, start, end in zip(joints, start_pose, end_pose):
            target = start + (end - start) * smooth_t

            p.setJointMotorControl2(
                robot,
                joint,
                p.POSITION_CONTROL,
                targetPosition=target,
                force=200
            )

        p.stepSimulation()
        time.sleep(1 / 240)

def read_pose():
    return [p.getJointState(robot, joint)[0] for joint in joints]

for cycle in range(3):
    print(f"Cycle {cycle + 1}: moving A → B")
    move_smoothly(read_pose(), pose_b)

    print(f"Cycle {cycle + 1}: moving B → A")
    move_smoothly(read_pose(), pose_a)

print("Motion cycle complete.")

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)

p.disconnect()