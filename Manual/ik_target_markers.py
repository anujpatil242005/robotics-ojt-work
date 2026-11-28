import time
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)
p.loadURDF("plane.urdf")

robot = p.loadSDF("kuka_iiwa/kuka_with_gripper.sdf")[0]
end_effector_link = 6
joints = list(range(7))

x_slider = p.addUserDebugParameter("Target X (m)", 0.2, 0.7, 0.4)
y_slider = p.addUserDebugParameter("Target Y (m)", -0.4, 0.4, 0.0)
z_slider = p.addUserDebugParameter("Target Z (m)", 0.2, 0.8, 0.5)

target_marker = p.addUserDebugPoints(
    [[0.4, 0.0, 0.5]],
    [[1, 0, 0]],
    pointSize=12
)
actual_marker = p.addUserDebugPoints(
    [[0.4, 0.0, 0.5]],
    [[0, 1, 0]],
    pointSize=12
)

while p.isConnected():
    target_position = [
        p.readUserDebugParameter(x_slider),
        p.readUserDebugParameter(y_slider),
        p.readUserDebugParameter(z_slider)
    ]

    joint_angles = p.calculateInverseKinematics(
        robot, end_effector_link, target_position
    )

    for joint, angle in zip(joints, joint_angles):
        p.setJointMotorControl2(
            robot, joint, p.POSITION_CONTROL,
            targetPosition=angle, force=200
        )

    p.stepSimulation()

    actual_position = p.getLinkState(
        robot, end_effector_link, computeForwardKinematics=True
    )[4]

    p.removeUserDebugItem(target_marker)
    p.removeUserDebugItem(actual_marker)

    target_marker = p.addUserDebugPoints(
        [target_position], [[1, 0, 0]], pointSize=12
    )
    actual_marker = p.addUserDebugPoints(
        [actual_position], [[0, 1, 0]], pointSize=12
    )

    time.sleep(1 / 240)

p.disconnect()