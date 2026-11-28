import pybullet as p
import pybullet_data

p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())

robot = p.loadURDF(
    "kuka_iiwa/model.urdf",
    useFixedBase=True
)

p.stepSimulation()

finger_shape = p.createCollisionShape(
    p.GEOM_BOX,
    halfExtents=[0.015, 0.015, 0.06]
)
finger_visual = p.createVisualShape(
    p.GEOM_BOX,
    halfExtents=[0.015, 0.015, 0.06],
    rgbaColor=[0.15, 0.15, 0.15, 1]
)

# The flange is near z=1.261 m. Put the fingers below it.
for x in [-0.03, 0.03]:
    p.createMultiBody(
        baseMass=0,
        baseCollisionShapeIndex=finger_shape,
        baseVisualShapeIndex=finger_visual,
        basePosition=[x, 0, 1.14]
    )

input("Check the two fingers in the window, then press Enter...")
p.disconnect()