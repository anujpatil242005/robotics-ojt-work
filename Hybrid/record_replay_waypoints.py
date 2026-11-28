import csv
import time
import pybullet as p
import pybullet_data

CSV_FILE = "waypoints.csv"
STEP = 0.01
RECORD_SECONDS = 0.1  # Minimum time between saved points

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)
p.setTimeStep(1 / 240)

p.loadURDF("plane.urdf")
robot = p.loadURDF(
    "kuka_iiwa/model.urdf",
    basePosition=[0, 0, 0],
    useFixedBase=True
)

end_effector = 6
target = [0.45, 0.0, 0.55]
recorded_points = []
last_record_time = 0

marker_shape = p.createVisualShape(
    p.GEOM_SPHERE, radius=0.025, rgbaColor=[1, 0, 0, 1]
)
marker = p.createMultiBody(
    baseMass=0,
    baseVisualShapeIndex=marker_shape,
    basePosition=target
)

print("W/S: X | A/D: Y | R/F: Z")
print("C: record point | P: replay saved points | Close window: quit")

def move_arm_to(position):
    angles = p.calculateInverseKinematics(robot, end_effector, position)
    for joint in range(7):
        p.setJointMotorControl2(
            robot,
            joint,
            p.POSITION_CONTROL,
            targetPosition=angles[joint],
            force=200
        )

def save_points():
    with open(CSV_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["x", "y", "z"])
        writer.writerows(recorded_points)
    print(f"Saved {len(recorded_points)} points to {CSV_FILE}")

def replay_points():
    if len(recorded_points) < 2:
        print("Record at least two points first.")
        return

    for start, end in zip(recorded_points, recorded_points[1:]):
        for step in range(121):
            if not p.isConnected():
                return

            t = step / 120
            position = [
                start[i] + t * (end[i] - start[i])
                for i in range(3)
            ]

            p.resetBasePositionAndOrientation(
                marker, position, [0, 0, 0, 1]
            )
            move_arm_to(position)
            p.stepSimulation()
            time.sleep(1 / 240)

try:
    while p.isConnected():
        keys = p.getKeyboardEvents()

        for key, axis, direction in [
            ("w", 0, 1), ("s", 0, -1),
            ("a", 1, 1), ("d", 1, -1),
            ("r", 2, 1), ("f", 2, -1)
        ]:
            code = ord(key)
            if code in keys and keys[code] & p.KEY_IS_DOWN:
                target[axis] += direction * STEP

        target[0] = max(0.15, min(target[0], 0.70))
        target[1] = max(-0.45, min(target[1], 0.45))
        target[2] = max(0.10, min(target[2], 0.85))

        p.resetBasePositionAndOrientation(marker, target, [0, 0, 0, 1])
        move_arm_to(target)
        p.stepSimulation()

        if ord("c") in keys and keys[ord("c")] & p.KEY_WAS_TRIGGERED:
            now = time.time()
            if now - last_record_time >= RECORD_SECONDS:
                recorded_points.append(target.copy())
                save_points()
                last_record_time = now

        if ord("p") in keys and keys[ord("p")] & p.KEY_WAS_TRIGGERED:
            replay_points()

        time.sleep(1 / 240)

finally:
    if p.isConnected():
        p.disconnect()