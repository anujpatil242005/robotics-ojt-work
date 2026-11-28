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
target_position = [0.45, 0.0, 0.55]

joint_limits = [
    p.getJointInfo(robot, i)[8:10]
    for i in range(7)
]
lower_limits = [limit[0] for limit in joint_limits]
upper_limits = [limit[1] for limit in joint_limits]
joint_ranges = [
    upper_limits[i] - lower_limits[i]
    for i in range(7)
]
rest_poses = [p.getJointState(robot, i)[0] for i in range(7)]

solution = p.calculateInverseKinematics(
    robot,
    end_effector,
    target_position,
    lowerLimits=lower_limits,
    upperLimits=upper_limits,
    jointRanges=joint_ranges,
    restPoses=rest_poses
)

time_step = 1 / 240
p.setTimeStep(time_step)

for i in range(7):
    p.setJointMotorControl2(
        robot,
        i,
        p.POSITION_CONTROL,
        targetPosition=solution[i],
        force=200
    )

while p.isConnected():
    p.stepSimulation()
    time.sleep(time_step)