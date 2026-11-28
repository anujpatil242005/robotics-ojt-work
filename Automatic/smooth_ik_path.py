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

start = [0.35, -0.15, 0.45]
finish = [0.35, 0.15, 0.45]
steps = 100

for i in range(steps + 1):
    t = i / steps

    # Interpolate the target position
    target = [
        start[axis] + t * (finish[axis] - start[axis])
        for axis in range(3)
    ]

    joint_angles = p.calculateInverseKinematics(
        robot,
        end_effector,
        target
    )

    p.setJointMotorControlArray(
        robot,
        range(7),
        p.POSITION_CONTROL,
        targetPositions=joint_angles[:7],
        forces=[200] * 7
    )

    # Let the simulated arm move toward this small step
    for _ in range(8):
        p.stepSimulation()
        time.sleep(1 / 240)

input("Press Enter to close...")
p.disconnect()