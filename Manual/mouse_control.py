import time
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)

p.loadURDF("plane.urdf")
robot = p.loadURDF("kuka_iiwa/model.urdf", useFixedBase=True)

end_effector = 6
target = [0.4, 0.0, 0.6]

# Show a marker at the current target
marker = p.createVisualShape(
    p.GEOM_SPHERE, radius=0.025, rgbaColor=[1, 0, 0, 1]
)
target_body = p.createMultiBody(
    baseMass=0, baseVisualShapeIndex=marker, basePosition=target
)

print("Click a point on the floor to move the arm toward it.")

while p.isConnected():
    # Read mouse clicks in the PyBullet window
    for event in p.getMouseEvents():
        if event[0] == p.MOUSE_BUTTON_LEFT and event[3] == 1:
            ray_from = event[4]
            ray_to = event[5]
            hit = p.rayTest(ray_from, ray_to)[0]

            if hit[0] != -1:
                hit_position = hit[3]
                target = [hit_position[0], hit_position[1], max(0.15, hit_position[2] + 0.2)]

                p.resetBasePositionAndOrientation(
                    target_body, target, [0, 0, 0, 1]
                )

                angles = p.calculateInverseKinematics(
                    robot, end_effector, target
                )

                for joint in range(7):
                    p.setJointMotorControl2(
                        robot, joint, p.POSITION_CONTROL,
                        targetPosition=angles[joint], force=200
                    )

                print("New target:", target)

    p.stepSimulation()
    time.sleep(1 / 240)