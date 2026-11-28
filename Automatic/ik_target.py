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
target = [0.35, 0.15, 0.45]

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

for _ in range(240 * 5):
    p.stepSimulation()
    time.sleep(1 / 240)

actual_position = p.getLinkState(
    robot,
    end_effector,
    computeForwardKinematics=True
)[4]

print("Target position:", target)
print("Actual end-effector position:", actual_position)

input("Press Enter to close the simulation...")
p.disconnect()