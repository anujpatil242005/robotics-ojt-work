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

end_effector = 6
time_step = 1 / 240
p.setTimeStep(time_step)

pickup = [0.45, -0.15, 0.45]
dropoff = [0.45, 0.15, 0.45]
safe_height = 0.65

def move_to(target, duration=2.0):
    solution = p.calculateInverseKinematics(
        robot, end_effector, target
    )

    for joint in range(7):
        p.setJointMotorControl2(
            robot, joint, p.POSITION_CONTROL,
            targetPosition=solution[joint], force=200
        )

    for _ in range(int(duration / time_step)):
        p.stepSimulation()
        time.sleep(time_step)

try:
    while p.isConnected():
        # Move above the pickup point, then lower
        move_to([pickup[0], pickup[1], safe_height])
        move_to(pickup)
        time.sleep(1)

        # Lift, move above the drop-off point, then lower
        move_to([pickup[0], pickup[1], safe_height])
        move_to([dropoff[0], dropoff[1], safe_height])
        move_to(dropoff)
        time.sleep(1)

        # Return to the safe height
        move_to([dropoff[0], dropoff[1], safe_height])
        time.sleep(1)

except KeyboardInterrupt:
    pass
finally:
    p.disconnect()