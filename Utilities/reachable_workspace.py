import time
import pybullet as p
import pybullet_data

# Start PyBullet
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
reachable_count = 0
unreachable_count = 0

# Test a grid of XYZ target positions
x_values = [0.25, 0.35, 0.45, 0.55, 0.65]
y_values = [-0.30, -0.15, 0.0, 0.15, 0.30]
z_values = [0.25, 0.40, 0.55, 0.70]

for x in x_values:
    for y in y_values:
        for z in z_values:
            target = [x, y, z]

            joint_angles = p.calculateInverseKinematics(
                robot,
                end_effector,
                target
            )

            # Move the simulated joints to the IK solution
            for joint_index in range(7):
                p.resetJointState(
                    robot,
                    joint_index,
                    joint_angles[joint_index]
                )

            actual = p.getLinkState(
                robot,
                end_effector,
                computeForwardKinematics=True
            )[4]

            error = sum(
                (target[i] - actual[i]) ** 2
                for i in range(3)
            ) ** 0.5

            if error < 0.03:
                color = [0, 0.8, 0]  # Green: reached within 3 cm
                reachable_count += 1
            else:
                color = [1, 0, 0]    # Red: not reached within 3 cm
                unreachable_count += 1

            p.addUserDebugText(
                "o",
                target,
                textColorRGB=color,
                textSize=1.5,
                lifeTime=0
            )

            p.stepSimulation()

print(f"Reachable sample points: {reachable_count}")
print(f"Unreachable sample points: {unreachable_count}")
print("Green = within 3 cm; red = farther away.")

input("Press Enter in this terminal to close PyBullet...")
p.disconnect()