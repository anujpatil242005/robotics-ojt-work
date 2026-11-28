import time
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)
p.setTimeStep(1 / 240)

p.loadURDF("plane.urdf")
robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]

end_effector = 6
target = [0.3, 0.2, 0.5]

# Read limits for the seven revolute arm joints
joint_limits = []
for joint in range(7):
    info = p.getJointInfo(robot, joint)
    joint_limits.append((info[8], info[9]))

joint_angles = p.calculateInverseKinematics(
    robot, end_effector, target
)

for joint, angle in enumerate(joint_angles[:7]):
    lower, upper = joint_limits[joint]
    safe_angle = max(lower, min(angle, upper))

    p.setJointMotorControl2(
        robot,
        joint,
        p.POSITION_CONTROL,
        targetPosition=safe_angle,
        force=200,
    )

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)