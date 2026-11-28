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

# A small visual box representing an object
object_id = p.loadURDF(
    "cube_small.urdf",
    basePosition=pickup,
    useFixedBase=True
)

# Two small visual blocks representing gripper fingers
finger_ids = []
for offset in [-0.04, 0.04]:
    finger = p.loadURDF(
        "cube_small.urdf",
        basePosition=[pickup[0] + offset, pickup[1], pickup[2]],
        useFixedBase=True,
        globalScaling=0.35
    )
    finger_ids.append(finger)

def move_to(target, duration=2.0):
    solution = p.calculateInverseKinematics(robot, end_effector, target)

    for joint in range(7):
        p.setJointMotorControl2(
            robot, joint, p.POSITION_CONTROL,
            targetPosition=solution[joint], force=200
        )

    for _ in range(int(duration / time_step)):
        p.stepSimulation()
        time.sleep(time_step)

def move_visual_object(position):
    p.resetBasePositionAndOrientation(
        object_id, position, [0, 0, 0, 1]
    )

try:
    while p.isConnected():
        # Approach and close the visual fingers
        move_to([pickup[0], pickup[1], safe_height])
        move_to(pickup)

        p.resetBasePositionAndOrientation(
            finger_ids[0], [pickup[0] - 0.02, pickup[1], pickup[2]], [0, 0, 0, 1]
        )
        p.resetBasePositionAndOrientation(
            finger_ids[1], [pickup[0] + 0.02, pickup[1], pickup[2]], [0, 0, 0, 1]
        )
        time.sleep(0.5)

        # Lift and move the visual object with the arm
        move_to([pickup[0], pickup[1], safe_height])
        move_to([dropoff[0], dropoff[1], safe_height])
        move_to(dropoff)
        move_visual_object(dropoff)
        time.sleep(0.5)

        # Open the visual fingers
        p.resetBasePositionAndOrientation(
            finger_ids[0], [dropoff[0] - 0.04, dropoff[1], dropoff[2]], [0, 0, 0, 1]
        )
        p.resetBasePositionAndOrientation(
            finger_ids[1], [dropoff[0] + 0.04, dropoff[1], dropoff[2]], [0, 0, 0, 1]
        )

        move_to([dropoff[0], dropoff[1], safe_height])
        move_visual_object(pickup)

except KeyboardInterrupt:
    pass
finally:
    p.disconnect()