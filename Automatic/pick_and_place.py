import time

import pybullet as p
import pybullet_data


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
joint_count = 7

# Small cube to pick up
cube_start = [0.55, 0.0, 0.03]
cube = p.loadURDF(
    "cube_small.urdf",
    basePosition=cube_start,
    globalScaling=0.7
)

target_orientation = p.getQuaternionFromEuler([0, 0, 0])


def move_to(position, steps=180):
    joint_angles = p.calculateInverseKinematics(
        robot,
        end_effector,
        position,
        targetOrientation=target_orientation
    )

    for joint_index in range(joint_count):
        p.setJointMotorControl2(
            robot,
            joint_index,
            p.POSITION_CONTROL,
            targetPosition=joint_angles[joint_index],
            force=200,
            maxVelocity=1
        )

    for _ in range(steps):
        p.stepSimulation()
        time.sleep(1 / 240)


print("Moving above the cube...")
move_to([0.55, 0.0, 0.25])

print("Moving down to the cube...")
move_to([0.55, 0.0, 0.08])

# Attach the cube to the end effector
constraint = p.createConstraint(
    parentBodyUniqueId=robot,
    parentLinkIndex=end_effector,
    childBodyUniqueId=cube,
    childLinkIndex=-1,
    jointType=p.JOINT_FIXED,
    jointAxis=[0, 0, 0],
    parentFramePosition=[0, 0, 0],
    childFramePosition=[0, 0, 0]
)

print("Lifting the cube...")
move_to([0.55, 0.0, 0.30])

print("Moving to the drop-off point...")
move_to([0.35, 0.25, 0.30])

print("Lowering the cube...")
move_to([0.35, 0.25, 0.08])

# Release the cube
p.removeConstraint(constraint)

print("Moving the arm away...")
move_to([0.35, 0.25, 0.30])

print("Pick-and-place finished. Close the PyBullet window to exit.")

while p.isConnected():
    p.stepSimulation()
    time.sleep(1 / 240)