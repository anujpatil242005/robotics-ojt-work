import time
import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)

p.loadURDF("plane.urdf")
robot = p.loadURDF(
    "kuka_iiwa/model.urdf",
    useFixedBase=True
)

p.stepSimulation()

end_effector = 6
link_state = p.getLinkState(
    robot,
    end_effector,
    computeForwardKinematics=True
)
link_pos = link_state[4]
link_orn = link_state[5]

# Finger shape: 3 cm wide, 12 cm long
half_extents = [0.015, 0.015, 0.06]
collision_shape = p.createCollisionShape(
    p.GEOM_BOX,
    halfExtents=half_extents
)
visual_shape = p.createVisualShape(
    p.GEOM_BOX,
    halfExtents=half_extents,
    rgbaColor=[0.15, 0.15, 0.15, 1]
)

# Finger centers, expressed in the end-effector's local coordinates.
# They sit slightly apart and extend below the flange.
finger_offsets = [
    [-0.03, 0, -0.08],
    [ 0.03, 0, -0.08]
]

for offset in finger_offsets:
    world_pos, world_orn = p.multiplyTransforms(
        link_pos, link_orn,
        offset, [0, 0, 0, 1]
    )

    finger = p.createMultiBody(
        baseMass=0.05,
        baseCollisionShapeIndex=collision_shape,
        baseVisualShapeIndex=visual_shape,
        basePosition=world_pos,
        baseOrientation=world_orn
    )

    p.createConstraint(
        parentBodyUniqueId=robot,
        parentLinkIndex=end_effector,
        childBodyUniqueId=finger,
        childLinkIndex=-1,
        jointType=p.JOINT_FIXED,
        jointAxis=[0, 0, 0],
        parentFramePosition=offset,
        childFramePosition=[0, 0, 0]
    )

print("Gripper attached. Inspect the fingers in the PyBullet window.")
input("Press Enter to close...")
p.disconnect()